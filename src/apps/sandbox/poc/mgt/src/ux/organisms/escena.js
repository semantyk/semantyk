import { dolly } from "../../logic/camara.ts";

export function instalarGestosEscena(HS) {
  const { signal } = HS;
  const opciones = { signal };
  const punteros = new Map();
  const punto = e => ({ x: e.clientX, y: e.clientY });
  const distancia = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
  const medio = (a, b) => ({ x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 });

  HS.enEjes = (dx, dy) => {
    const ejes = (HS.ESP.d === 1 ? [[1, 0, 0]] : HS.ESP.d === 2 ? [[1, 0, 0], [0, 0, 1]] : [])
      .map(e => { const r = HS.rot(e); return [r[0], -r[2]]; })
      .filter(v => Math.hypot(...v) > 1e-6);
    if (!ejes.length) return [0, 0];
    if (ejes.length === 1 || Math.abs(ejes[0][0] * ejes[1][1] - ejes[0][1] * ejes[1][0]) < 1e-6) {
      const v = ejes.length === 1 || Math.hypot(...ejes[0]) >= Math.hypot(...ejes[1]) ? ejes[0] : ejes[1];
      const n = Math.hypot(...v), s = (dx * v[0] + dy * v[1]) / n;
      return [s * v[0] / n, s * v[1] / n];
    }
    return [dx, dy];
  };
  HS.dragEjes = () => HS.enCero() && HS.ESP.en && (HS.ESP.d === 1 || HS.ESP.d === 2);

  function panea(dx, dy) {
    const [x, y] = HS.dragEjes() ? HS.enEjes(dx, dy) : [dx, dy];
    HS.panX += x;
    HS.panY += y;
  }

  HS.s.addEventListener("contextmenu", e => e.preventDefault(), opciones);
  HS.s.addEventListener("pointerdown", e => {
    if (punteros.size && (e.pointerType !== "touch" || punteros.size === 2)) return;
    e.preventDefault();
    HS.centro = null;
    punteros.set(e.pointerId, { ...punto(e), pan: e.button > 0 || e.shiftKey, anda: !HS.enCero() });
    if (punteros.size > 1) for (const p of punteros.values()) p.anda = true;
    HS.s.setPointerCapture(e.pointerId);
  }, opciones);
  HS.s.addEventListener("pointermove", e => {
    const p = punteros.get(e.pointerId), pos = punto(e);
    if (!p) {
      if (!punteros.size && e.pointerType !== "touch" && HS.enCero()) HS.ponEncima(HS.formaEn(pos));
      return;
    }
    if (punteros.size === 2) {
      const otro = [...punteros.values()].find(q => q !== p);
      const a = medio(p, otro), b = medio(pos, otro);
      dolly(HS, distancia(pos, otro) / Math.max(1, distancia(p, otro)));
      panea(b.x - a.x, b.y - a.y);
    } else {
      const dx = pos.x - p.x, dy = pos.y - p.y;
      if (!p.anda && distancia(p, pos) < HS.UMBRAL) return;
      p.anda = true;
      if (p.pan || HS.dragEjes()) panea(dx, dy);
      else {
        HS.yaw += dx * .008;
        HS.pitch = Math.max(-Math.PI / 2, Math.min(Math.PI / 2, HS.pitch + dy * .008));
      }
    }
    Object.assign(p, pos);
  }, opciones);
  function suelta(e) {
    const p = punteros.get(e.pointerId);
    punteros.delete(e.pointerId);
    if (e.type === "pointerup" && p && HS.enCero() && !p.anda && !p.pan) {
      HS.toca(HS.formaEn(punto(e)));
      HS.ponEncima(e.pointerType === "touch" ? null : HS.formaEn(punto(e)));
    }
  }
  for (const t of ["pointerup", "pointercancel", "lostpointercapture"]) HS.s.addEventListener(t, suelta, opciones);
  HS.s.addEventListener("pointerleave", () => { if (!punteros.size && HS.enCero()) HS.ponEncima(null); }, opciones);
  addEventListener("keydown", e => {
    if (e.key !== "Escape" || !punteros.size) return;
    for (const id of punteros.keys()) if (HS.s.hasPointerCapture(id)) HS.s.releasePointerCapture(id);
    punteros.clear();
  }, opciones);
  HS.s.addEventListener("wheel", e => {
    e.preventDefault();
    HS.centro = null;
    dolly(HS, Math.exp(-e.deltaY * (e.ctrlKey ? .01 : .0015)));
  }, { ...opciones, passive: false });
}
