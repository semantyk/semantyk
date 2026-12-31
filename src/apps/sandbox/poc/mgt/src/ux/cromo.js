import { HS } from "../logic/vivo.js";
import { ponCara } from "./atoms/icono.js";

export function instalar() {
  const { signal } = HS;
  const $ = HS.$ = id => document.getElementById(id);
  HS.rotula = (el, texto) => {
    if (!el) return;
    if (texto) {
      el.dataset.tip = texto;
      el.setAttribute("aria-label", texto);
    } else el.removeAttribute("data-tip");
    // Si su tooltip está a la vista, cambia con él.
    if (HS.tipDeGet() === el) HS.muestra(texto ? el : null);
  };
  HS.apaga = (el, menu, on) => {
    if (!el) return;
    el.disabled = !on;
    if (!on) {
      if (menu && HS.morph?.abierto === menu) HS.abre(null);
      HS.rotula(el, null);
    }
  };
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
      for (const i of [1, 2, 3, 4]) $("t" + i).setAttribute("aria-pressed", String(i === destino));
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
      botones.forEach((b, j) => b.setAttribute("aria-pressed", String(j === k)));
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
}
