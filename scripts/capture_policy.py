"""Read-only asset transport for public inspections."""
import ipaddress
import json
from pathlib import Path
import re
import socket
import subprocess
import tempfile
import time
from urllib.parse import urlsplit


def origin(url):
    parts = urlsplit(url)
    if (parts.scheme != 'https' or not parts.hostname or parts.username is not None
            or parts.password is not None or parts.port not in (None, 443)
            or not re.fullmatch(r'(?!-)[a-z0-9-]{1,63}(?<!-)(\.(?!-)[a-z0-9-]{1,63}(?<!-))*\.?', parts.hostname)
            or any(ord(c) < 32 or c == chr(92) for c in url)):
        raise ValueError('Expected a public HTTPS URL on port 443 without credentials')
    return parts.hostname.lower()


class PublicAssets:
    def __init__(self, target, assets):
        self.hosts = {origin(target)}
        for asset in assets:
            if urlsplit(asset).path not in ('', '/') or urlsplit(asset).query or urlsplit(asset).fragment:
                raise ValueError('Specify an asset origin without a path or query')
            self.hosts.add(origin(asset))
        self.addresses = {}
        self.deadline = time.monotonic() + 45
        self.remaining = 32 * 1024 * 1024
        self.requests = 0
        self.cache = {}

    def read(self, url):
        """Return (status, headers, body); repeat GETs in one context reuse the verified response."""
        host = origin(url)
        if url in self.cache:
            return self.cache[url]
        self.requests += 1
        remaining_time = self.deadline - time.monotonic()
        if host not in self.hosts or self.requests > 150 or self.remaining <= 0 or remaining_time <= 0:
            raise ValueError('Asset outside capture allowance')
        if host not in self.addresses:
            addresses = [ipaddress.ip_address(row[4][0]) for row in
                         socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)]
            if not addresses or any(not addr.is_global or addr.is_multicast or addr.is_reserved
                                    or addr.is_link_local or addr.is_loopback for addr in addresses):
                raise ValueError('Public destination required')
            self.addresses[host] = list(dict.fromkeys(addresses))
        limit = min(self.remaining, 8 * 1024 * 1024)
        with tempfile.TemporaryDirectory() as tmp:
            body = Path(tmp) / 'body'
            for address in list(self.addresses[host]):
                remaining_time = self.deadline - time.monotonic()
                if remaining_time <= 0:
                    raise ValueError('Asset outside capture allowance')
                pin = f'[{address}]' if address.version == 6 else str(address)
                try:
                    result = subprocess.run([
                        'curl', '-q', '--silent', '--globoff', '--noproxy', '*', '--proto', '=https',
                        '--resolve', f'{host}:443:{pin}', '--max-time', str(min(8, remaining_time)),
                        '--max-filesize', str(limit), '--output', str(body), '--write-out',
                        '%{json}\n%{header_json}', '--', url
                    ], capture_output=True, check=True, timeout=10)
                    self.addresses[host].remove(address)
                    self.addresses[host].insert(0, address)
                    break
                except subprocess.CalledProcessError as exc:
                    if exc.returncode != 7 or address == self.addresses[host][-1]:
                        raise
            metadata, headers = result.stdout.split(b"\n", 1)
            info = json.loads(metadata)
            # Redirects go back to the browser, whose follow-up request passes the same origin check.
            if not 200 <= info['http_code'] < 400:
                raise ValueError('Asset unavailable')
            data = body.read_bytes() if body.exists() else b''
            self.remaining -= len(data)
            allowed = {'content-type', 'content-security-policy', 'access-control-allow-origin',
                       'cross-origin-resource-policy', 'x-content-type-options', 'content-encoding', 'location'}
            response_headers = {key: ', '.join(values) for key, values in json.loads(headers).items()
                                if key.lower() in allowed}
            self.cache[url] = info['http_code'], response_headers, data
            return self.cache[url]
