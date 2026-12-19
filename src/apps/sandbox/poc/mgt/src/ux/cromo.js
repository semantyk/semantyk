import { HS } from "../logic/vivo.js";
import { ponCara } from "./atoms/icono.js";
import { instalarTema } from "./atoms/tema.js";

export function instalar() {
  const { signal } = HS;
  const $ = HS.$ = id => document.getElementById(id);
  HS.rotula = (el, texto) => {
    if (!el) return;
    if (texto) {
      el.dataset.tip = texto;
      el.setAttribute("aria-label", texto);
    } else {
      el.removeAttribute("data-tip");
      if (HS.tipDeGet?.() === el) HS.muestra?.(null);
    }
  };
  HS.apaga = (el, menu, on) => {
    if (!el) return;
    el.disabled = !on;
    if (!on) {
      if (menu && HS.morph?.abierto === menu) HS.abre(null);
      HS.rotula(el, null);
    }
  };
  instalarTema(HS);
  const tip = HS.crearTooltip(signal);
  HS.muestra = tip.muestra;
  HS.tipDeGet = () => tip.tipDe;
  HS.morph = HS.crearMorph({ ui: $("ui"), muestra: tip.muestra, signal });
  HS.abre = HS.morph.abre;
  HS.ponCara = ponCara;

  HS.setTab = n => {
    const destino = +n === 4 ? 4 : 3;
    const cambia = () => {
      const anterior = HS.tab;
      HS.tab = destino;
      document.documentElement.dataset.tab = String(destino);
      for (const i of [1, 2, 3, 4]) $("t" + i).classList.toggle("on", i === destino);
      HS.cambiaSitio(destino, anterior);
      HS.sbPinta();
    };
    if (destino !== HS.tab && HS.ESCENA) HS.conFunde(cambia);
    else cambia();
  };
  for (const i of [1, 2, 3, 4]) $("t" + i).addEventListener("click", () => HS.setTab(i), { signal });

  function grupo(ids, valor, elige) {
    const botones = ids.map($);
    function pinta(k) {
      botones.forEach((b, j) => {
        b.classList.toggle("on", j === k);
        b.setAttribute("aria-pressed", String(j === k));
      });
      elige(k);
    }
    botones.forEach((b, k) => b.addEventListener("click", () => pinta(k), { signal }));
    pinta(valor);
  }
  grupo(["r0", "r1", "r2"], HS.VE.rp, k => {
    HS.VE.rp = k;
    $("m4").disabled = $("m3").disabled = k !== 0;
  });
  grupo(["m4", "m3"], HS.VE.cuatro ? 0 : 1, k => { HS.VE.cuatro = k === 0; });
  grupo(["u0", "u1", "u2"], HS.VT.rp, k => { HS.VT.rp = k; });

  const cabeEsp = () => {
    const lista = $("lista3"), ctl = $("ctl3");
    if (!lista || !ctl) return;
    lista.style.removeProperty("max-height");
    if (document.documentElement.dataset.cero !== "1" || getComputedStyle(lista).display === "none") return;
    const max = lista.clientHeight;
    if (!(max > 0) || lista.scrollHeight <= max + 1) return;
    const cs = getComputedStyle(lista);
    const padT = parseFloat(cs.paddingTop) || 0, padB = parseFloat(cs.paddingBottom) || 0;
    const st = lista.scrollTop;
    lista.scrollTop = 0;
    const box = lista.getBoundingClientRect();
    const limit = box.top + max - padB;
    let corte = box.top + padT, cortada = null;
    for (const f of lista.querySelectorAll(".forma")) {
      if (f.closest(".plega.fuera") || cortada?.contains(f)) continue;
      const r = f.getBoundingClientRect();
      if (r.height < 1 || r.height > max - padT - padB + 1) continue;
      if (r.bottom <= limit + 0.75) corte = Math.max(corte, r.bottom);
      else if (r.top < limit) cortada = f;
    }
    lista.scrollTop = st;
    const alto = corte - box.top + padB;
    if (alto > padT + padB && alto + 1 < max) lista.style.maxHeight = `${alto}px`;
  };
  const agenda = () => requestAnimationFrame(cabeEsp);
  addEventListener("resize", agenda, { signal });
  const ro = new ResizeObserver(agenda);
  ro.observe($("lista3"));
  ro.observe($("ctl3"));
  signal.addEventListener("abort", () => ro.disconnect(), { once: true });
  agenda();
}
