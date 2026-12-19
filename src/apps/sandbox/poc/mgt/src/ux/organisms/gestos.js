export function instalarGestos(HS) {
const { $, signal } = HS;
let gesto;
signal.addEventListener("abort", () => termina(null), { once: true });
HS.UMBRAL = 4;
function arrastra(e, inicia, toca, scroll) {
 if (e.button || gesto) return;
 e.preventDefault();
 $("ui").setPointerCapture(e.pointerId);
 gesto = { id: e.pointerId, x: e.clientX, y: e.clientY, inicia, toca, scroll };
}
function termina(pt, confirma = false) {
 if (!gesto) return;
 const { activo, toca, id } = gesto;
 gesto = null;
 if ($("ui")?.hasPointerCapture(id)) $("ui").releasePointerCapture(id);
 if (activo) activo.fin(pt); else if (confirma) toca?.();
}
function puntero(e) {
 if (gesto?.id !== e.pointerId) return;
 const pt = { x: e.clientX, y: e.clientY };
 if (e.type === "pointermove") {
  const dx = pt.x - gesto.x, dy = pt.y - gesto.y;
  if (!gesto.activo && Math.hypot(dx, dy) >= HS.UMBRAL) {
   const menu = gesto.scroll, y = menu?.scrollTop;
   gesto.activo = menu && Math.abs(dy) > 2 * Math.abs(dx)
    ? { mueve: (_, __, d) => { menu.scrollTop = y - d; }, fin: () => {} }
    : gesto.inicia();
  }
  return gesto.activo?.mueve(pt, dx, dy);
 }
 termina(e.type === "pointerup" ? pt : null, e.type === "pointerup");
}
for (const tipo of ["pointermove", "pointerup", "pointercancel", "lostpointercapture"])
 window.addEventListener(tipo, puntero, { signal });
window.addEventListener("keydown", e => {
 if (e.key === "Escape" && gesto) { e.preventDefault(); termina(null); }
}, { signal, capture: true });
function reordena(cont, cambio, w, r) {
 const filas = [...cont.children], antes = filas.map(o => o === w ? r : o.getBoundingClientRect());
 for (const o of filas) { o.classList.add("ya"); o.style.translate = ""; }
 cambio();
 const fin = filas.map(o => o.getBoundingClientRect());
 filas.forEach((o, i) => o.style.translate = `${antes[i].left - fin[i].left}px ${antes[i].top - fin[i].top}px`);
 void cont.offsetHeight;
 for (const o of filas) { o.classList.remove("ya"); o.style.translate = ""; }
}
function desplaza(fc, w, { col = [], cambia, hace, meta }) {
 const filas = col.map(([n, el]) => ({ n, el, r: el.getBoundingClientRect() })).sort((a, b) => a.r.top - b.r.top);
 const i = filas.findIndex(o => o.el === w), sep = filas.length > 1 ? filas[1].r.top - filas[0].r.bottom : 0;
 const r = fc.getBoundingClientRect(), g = w ? fc.cloneNode(true) : document.createElement("div");
 if (!w) { g.className = "meta"; g.innerHTML = fc.innerHTML; HS.abre(null); }
 else {
  for (const x of [g, ...g.querySelectorAll("[id],[data-k],[data-f],[data-c],[data-h],[data-w],[tabindex]")])
   for (const a of ["id", "data-k", "data-f", "data-c", "data-h", "data-w", "tabindex"]) x.removeAttribute(a);
  g.style.width = r.width + "px"; w.classList.add("hueco");
  if (fc.matches(".item")) { w.classList.add("arr"); fc.style.visibility = "hidden"; }
 }
 g.classList.add("fantasma"); g.inert = true;
 Object.assign(g.style, { left: r.left + "px", top: r.top + "px" });
 document.body.append(g);
 let j = i;
 return {
  mueve(pt, dx, dy) {
   g.style.translate = `${dx}px ${dy}px`;
   if (meta) return HS.T3.apunta(meta, HS.T3.en(pt) ? pt : null);
   const centro = r.top + r.height / 2 + dy;
   const k = filas.filter((o, n) => n !== i && o.r.top + o.r.height / 2 < centro).length;
   if (k === j) return;
   j = k; const orden = filas.slice();
   if (cambia) [orden[i], orden[j]] = [orden[j], orden[i]]; else orden.splice(j, 0, orden.splice(i, 1)[0]);
   let y = filas[0].r.top;
   for (const { el, r } of orden) { el.style.translate = `0 ${y - r.top}px`; y += r.height + sep; }
  },
  fin(pt) {
   const rect = pt && w && g.getBoundingClientRect(); g.remove();
   if (meta) { HS.T3.apunta(meta, null); if (pt && HS.T3.en(pt)) HS.T3.suelta(meta, pt); }
   if (!w) return;
   w.classList.remove("hueco", "arr"); fc.style.visibility = "";
   if (!pt || !w.isConnected) { for (const { el } of filas) el.style.translate = ""; return; }
   reordena(w.parentNode, () => { if (j !== i) hace(filas[j].n, j); }, w, rect);
  }
 };
}
HS.arrastra = arrastra;
HS.desplaza = desplaza;
HS.reordena = reordena;
}
