import { eleva, viaje, rect } from "./molecules/morphViaje.js";

export function crearMorph({ ui, muestra, signal }) {
  const activos = new Map();
  const ctl = new AbortController();
  const html = document.documentElement;
  let abierto = null;
  const focoTeclado = () => html.dataset.foco === "tab";
  const enfocaBoton = boton => boton.focus({ preventScroll: true, focusVisible: focoTeclado() });

  function recoge(estado, cerrar) {
    const { sel, menu, boton, estilos, hueco, pistas, copias } = estado;
    for (const a of pistas) a.cancel();
    for (const el of copias) el.remove();
    pistas.length = copias.length = 0;
    for (const el of menu.querySelectorAll(".viajando")) el.classList.remove("viajando");
    sel.classList.remove("morphing");
    if (!cerrar) return;
    activos.delete(menu);
    if (abierto === menu) abierto = null;
    sel.classList.remove("abierto", "suelto");
    menu.classList.remove("abierto");
    boton.setAttribute("aria-expanded", "false");
    [sel.style.cssText, menu.style.cssText] = estilos;
    if (boton.parentElement === hueco) {
      hueco.append(menu);
      hueco.classList.remove("morph-hueco");
      sel.remove();
    } else if (hueco.parentNode) hueco.replaceWith(sel);
    else sel.remove();
    if (estado.devuelve && !ctl.signal.aborted && boton.isConnected &&
        (document.activeElement === document.body || menu.contains(document.activeElement))) {
      enfocaBoton(boton);
    }
  }

  function transicion(estado, cerrar) {
    const { sel, menu, origen, inicio, caja, pistas } = estado;
    estado.cerrar = cerrar;
    if (pistas.length) {
      for (const pista of pistas) pista.reverse();
      return;
    }
    const css = getComputedStyle(document.documentElement);
    const tiempo = css.getPropertyValue("--mor").trim();
    const reloj = {
      duration: parseFloat(tiempo) * (tiempo.endsWith("ms") ? 1 : 1000),
      easing: css.getPropertyValue("--e").trim(),
      direction: cerrar ? "reverse" : "normal",
      fill: "both",
    };
    const plan = [];
    const anima = (el, frames) => plan.push([el, frames]);
    const fin = rect(sel);
    const estilo = getComputedStyle(sel);
    anima(sel, [inicio, { ...caja, borderRadius: estilo.borderTopLeftRadius, cornerShape: estilo.cornerShape }]);
    anima(menu, { transform: [`scale(${origen.width / fin.width},${origen.height / fin.height})`, "none"] });
    viaje(estado, fin, anima);
    for (const el of menu.querySelectorAll("button,.grupo,.tit,.regula")) anima(el, { opacity: [0, 1] });
    sel.classList.add("morphing");
    for (const [el, frames] of plan) pistas.push(el.animate(frames, reloj));
    const principal = pistas[0];
    principal.finished.then(() => {
      if (principal !== pistas[0]) return;
      recoge(estado, estado.cerrar);
      const el = document.activeElement;
      if (!estado.cerrar && el !== menu && menu.contains(el)) el.scrollIntoView({ block: "nearest" });
    }, () => {}); // cancel() al desmontar o reabrir.
  }

  const opcionesDe = menu => [...menu.querySelectorAll("button:enabled:not([hidden])")];
  function enfoca(menu) {
    const opciones = opcionesDe(menu);
    (opciones.find(b => b.classList.contains("on")) || opciones[0] || menu).focus();
  }
  function abre(menu, teclado = false, devuelve = true) {
    if (ctl.signal.aborted || abierto === menu) return;
    const previo = activos.get(abierto);
    abierto = null;
    if (previo) {
      previo.devuelve = devuelve && previo.menu.contains(document.activeElement);
      previo.menu.inert = true;
      previo.boton.setAttribute("aria-expanded", "false");
      transicion(previo, true);
    }
    if (!menu) return;
    muestra(null);
    const estado = activos.get(menu) || eleva(menu, rect(ui).left);
    abierto = menu;
    activos.set(menu, estado);
    menu.inert = false;
    estado.boton.setAttribute("aria-expanded", "true");
    transicion(estado, false);
    if (teclado) enfoca(menu);
    else menu.focus({ preventScroll: true });
  }

  function limpia() {
    ctl.abort();
    for (const estado of activos.values()) recoge(estado, true);
  }
  const opciones = { signal: ctl.signal };
  signal.addEventListener("abort", limpia, opciones);
  addEventListener("resize", () => abre(null), opciones);
  addEventListener("pointerdown", e => {
    delete html.dataset.foco;
    if (abierto && !abierto.parentElement.contains(e.target)) abre(null, false, false);
  }, opciones);
  addEventListener("keydown", e => {
    if (e.key === "Tab") html.dataset.foco = "tab";
    if (e.defaultPrevented) return;
    if (!abierto) {
      const boton = e.target.closest?.(".morph > button[aria-haspopup=menu]");
      if (boton && ["ArrowDown", "ArrowUp"].includes(e.key)) { e.preventDefault(); boton.click(); }
      return;
    }
    if (e.key === "Escape") {
      e.preventDefault();
      abre(null);
      return;
    }
    if (e.key === "Tab") {
      const estado = activos.get(abierto);
      const { boton } = estado;
      recoge(estado, true);
      if (boton.isConnected) enfocaBoton(boton);
      return;
    }
    if (!["ArrowDown", "ArrowUp", "Home", "End"].includes(e.key)) return;
    if (e.target.closest?.("input,textarea,select,[contenteditable=true]")) return;
    e.preventDefault();
    const lista = opcionesDe(abierto), i = lista.indexOf(document.activeElement);
    const k = e.key === "Home" ? 0 : e.key === "End" ? lista.length-1
      : i < 0 ? (e.key === "ArrowDown" ? 0 : lista.length-1)
      : (i + (e.key === "ArrowDown" ? 1 : -1) + lista.length) % lista.length;
    lista[k]?.focus();
  }, opciones);
  addEventListener("wheel", e => {
    if (abierto && !abierto.contains(e.target)) abre(null, false, false);
  }, { ...opciones, passive: true });
  return { get abierto() { return abierto; }, abre, limpia };
}
