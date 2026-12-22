/* Solo en la compilacion de prueba: recorre la app sola y deja constancia de errores y fluidez. */
(function () {
  function L(o) { console.log('ODTEST ' + JSON.stringify(o)); }
  addEventListener('error', function (e) { L({ err: e.message || ('recurso ' + ((e.target && (e.target.src || e.target.href)) || '?')), at: (e.filename || '').split('/').pop() + ':' + e.lineno }); }, true);
  addEventListener('unhandledrejection', function (e) { L({ rej: String((e.reason && (e.reason.stack || e.reason.message)) || e.reason).slice(0, 300) }); });
  if (!/^\/(index\.html)?$/.test(location.pathname)) return;
  var S = ['home', 'atlas', 'atlas-knee', 'learn', 'learn-chestinj', 'fx', 'patients', 'imaging', 'atlas-knee-ct', 'home'];
  function fps(cb) { var n = 0, t0 = performance.now(); (function f() { n++; var d = performance.now() - t0; d < 2000 ? requestAnimationFrame(f) : cb(Math.round(n * 1000 / d)); })(); }
  function wait(c, cb, k) { k = k || 0; if (c() || k > 120) cb(k); else setTimeout(function () { wait(c, cb, k + 1); }, 500); }
  addEventListener('load', function () {
    wait(function () { return window.APP && APP.go && window.ENGINE && ENGINE.catalog && ENGINE.catalog.chunks; }, function (k) {
      L({ listo: k / 2 + ' s', plataforma: window.OD_APP && OD_APP.platform, w: innerWidth, h: innerHeight, webgl: (function () { try { var g = document.createElement('canvas').getContext('webgl2'); return g ? g.getParameter(g.VERSION) : 'no'; } catch (e) { return String(e); } })(), sat: getComputedStyle(document.documentElement).getPropertyValue('--sat') });
      var i = 0;
      (function next() {
        if (i >= S.length) return L({ fin: 1, errores_vistos: 'arriba' });
        var h = S[i++];
        try { APP.go(h); } catch (e) { L({ err: 'go ' + h + ': ' + e.message }); }
        setTimeout(function () {
          fps(function (f) {
            var ob = document.documentElement;
            L({ paso: i, ruta: h, modo: APP.mode, hash: location.hash, fps: f, ancho_extra: ob.scrollWidth - innerWidth, txt: (document.body.innerText || '').replace(/\s+/g, ' ').slice(0, 80) });
            setTimeout(next, 7000);
          });
        }, 9000);
      })();
    });
  });
})();
