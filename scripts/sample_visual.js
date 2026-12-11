() => {
  const keys = ['fontFamily', 'fontSize', 'fontWeight', 'lineHeight', 'letterSpacing',
    'color', 'backgroundColor', 'padding', 'margin', 'gap', 'border', 'borderRadius',
    'boxShadow', 'display', 'gridTemplateColumns', 'opacity', 'transform'];
  const locator = element => {
    const parts = [];
    while (element.parentElement) {
      const index = Array.prototype.indexOf.call(element.parentElement.children, element) + 1;
      parts.unshift(element.localName + ':nth-child(' + index + ')');
      element = element.parentElement;
    }
    return ['html', ...parts].join(' > ');
  };
  const priority = {h1: 0, canvas: 0, button: 1, h2: 1, p: 2, h3: 2, main: 3, header: 3, section: 3, article: 3, nav: 4, a: 4, svg: 4};
  const visible = [];
  for (const [order, element] of [...document.querySelectorAll(Object.keys(priority).join(','))].entries()) {
    const rect = element.getBoundingClientRect();
    const css = getComputedStyle(element);
    if (!rect.width || !rect.height || rect.bottom <= 0 || rect.top >= innerHeight ||
        rect.right <= 0 || rect.left >= innerWidth || css.visibility === 'hidden' || css.display === 'none') continue;
    visible.push({order, element, rect, css});
  }
  const chosen = visible.sort((a, b) => priority[a.element.localName] - priority[b.element.localName] || a.order - b.order)
    .slice(0, 40).sort((a, b) => a.order - b.order);
  const elements = chosen.map(({element, rect, css}) => ({selector: locator(element), tag: element.localName,
    rect: rect.toJSON(), styles: Object.fromEntries(keys.map(key => [key, css[key]]))}));
  const root = document.documentElement;
  const shown = element => { const r = element.getBoundingClientRect(), s = getComputedStyle(element);
    return r.width > 0 && r.height > 0 && s.visibility === 'visible' && s.display !== 'none'; };
  const overflowCandidates = [], clippingCandidates = [];
  for (const element of document.querySelectorAll('body *')) {
    if (overflowCandidates.length >= 30 && clippingCandidates.length >= 30) break;
    if (!shown(element)) continue;
    const r = element.getBoundingClientRect(), s = getComputedStyle(element);
    if ((r.right > root.clientWidth + 2 || r.left < -2) && overflowCandidates.length < 30)
      overflowCandidates.push({selector: locator(element), left: Math.round(r.left), right: Math.round(r.right)});
    if (clippingCandidates.length < 30 && !element.children.length && element.textContent.trim() &&
        ((['hidden', 'clip'].includes(s.overflowX) && element.scrollWidth > element.clientWidth + 2) ||
         (['hidden', 'clip'].includes(s.overflowY) && element.scrollHeight > element.clientHeight + 2)))
      clippingCandidates.push({selector: locator(element), scroll: [element.scrollWidth, element.scrollHeight],
        client: [element.clientWidth, element.clientHeight]});
  }
  const checks = {overflowCandidates, clippingCandidates,
    brokenImages: [...document.images].filter(i => i.complete && !i.naturalWidth && i.getAttribute('src')).slice(0, 30).map(locator),
    imagesPending: [...document.images].filter(i => !i.complete).length, fontStatus: document.fonts.status};
  const css = getComputedStyle(root);
  const properties = Array.from(css).filter(key => key.startsWith('--')).slice(0, 128);
  return {elements, checks, rootVariables: Object.fromEntries(properties.map(key => [key,
    css.getPropertyValue(key).includes('url(') ? '[URL omitted]' : css.getPropertyValue(key).slice(0, 200)])),
    graphics: {svg: document.querySelectorAll('svg').length, canvas: document.querySelectorAll('canvas').length,
      contexts: [...document.querySelectorAll('canvas')].slice(0, 32).map(canvas => ({selector: locator(canvas),
        usage: window.__rstackCanvasUsage?.(canvas) || null}))},
    scrollY, overflow: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth),
    animations: document.getAnimations().slice(0, 32).map(animation => {
      const timing = animation.effect?.getTiming();
      return {name: animation.animationName || animation.transitionProperty || null,
        selector: animation.effect?.target instanceof Element ? locator(animation.effect.target) : null,
        duration: timing?.duration, delay: timing?.delay, easing: timing?.easing,
        progress: animation.effect?.getComputedTiming().progress,
        keyframes: animation.effect?.getKeyframes().slice(0, 12).map(frame => ({
          offset: frame.computedOffset, easing: frame.easing}))};
    })};
}
