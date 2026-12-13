(() => {
  const observed = new WeakMap();
  const original = HTMLCanvasElement.prototype.getContext;
  HTMLCanvasElement.prototype.getContext = function(type, ...options) {
    const context = original.call(this, type, ...options);
    if (context && !observed.has(this)) observed.set(this, {context: type, shaderCompilations: 0});
    return context;
  };
  for (const api of [window.WebGLRenderingContext, window.WebGL2RenderingContext]) {
    if (!api) continue;
    const compile = api.prototype.compileShader;
    api.prototype.compileShader = function(shader) {
      const record = observed.get(this.canvas);
      if (record) record.shaderCompilations++;
      return compile.call(this, shader);
    };
  }
  Object.defineProperty(window, '__rstackCanvasUsage', {value: canvas => observed.get(canvas) || null});
})();
