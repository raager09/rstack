"""Local stdio tools scoped to paths selected at server startup."""
import argparse
import json
from pathlib import Path
import sys

from evidence import extract, load_record
from platform_cli import SKILL

sys.path.insert(0, str(SKILL/'scripts'))
import research
import project_state


def main():
    from mcp.server.fastmcp import FastMCP
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path)
    parser.add_argument('--inspection', type=Path)
    args = parser.parse_args()
    server = FastMCP('rstack')
    rows = json.loads(research.INDEX.read_text(encoding='utf-8'))

    @server.tool()
    def references(query: str, profile: str = '', limit: int = 4) -> list:
        """Retrieve local catalog notes for a design question."""
        return research.search(rows, query=query, profile=profile, limit=limit)

    if args.inspection:
        saved = load_record(project_state.no_symlinks(args.inspection))

        @server.tool()
        def measured_tokens(width: int, state: str = 'settled') -> list:
            """Read measured styles and rendered fonts for one saved viewport and state."""
            return [row for row in extract(saved)['samples'] if row['width'] == width and row['state'] == state]

    if args.project:
        root = args.project.resolve()
        if not root.is_dir():
            parser.error('Project must be an existing directory')

        @server.tool()
        def project_direction() -> dict:
            """Read the selected project direction configuration and design document status."""
            paths = project_state.paths(root)
            config = project_state.load_json(paths['config'], project_state.validate_config, root=root)
            return {'config': config, 'has_design_document': project_state.no_symlinks(paths['design'], root).is_file()}

    server.run(transport='stdio')


if __name__ == '__main__':
    main()
