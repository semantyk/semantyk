import { release, resize } from "@semantyk/ux/lib/resize";
import { ORILLAS } from "./atoms/orilla.js";
import { eleva } from "./molecules/lugar.js";

export function crearMorph({ ui, muestra, signal }) {
  const activos = new Map();
  const ctl = new AbortController();
  const html = document.documentElement;
  let abierto = null;
  const focoTeclado = () => html.dataset.foco === "tab";
  const enfocaBoton = boton => boton.focus({ preventScroll: true, focusVisible: focoTeclado() });

  /** Devuelve el menú a su control. */
  function recoge(estado) {
    const { menu, boton, control, caja, estilos } = estado;
    release(menu);
    activos.delete(menu);
    if (abierto === menu) abierto = null;
    const enfocado = document.activeElement === document.body || menu.contains(document.activeElement);
    menu.classList.remove("abierto");
    menu.style.cssText = estilos;
    control.classList.remove("abierto");
    boton.setAttribute("aria-expanded", "false");
    control.append(menu);
    caja.remove();
    if (estado.devuelve && enfocado && !ctl.signal.aborted && boton.isConnected) enfocaBoton(boton);
  }

  function transicion(estado, cerrar) {
    const { menu, boton, caja } = estado;
    estado.cerrar = cerrar;
    // Sus orillas son de la lista abierta: mientras cambia de tamaño, no están.
    caja.querySelectorAll(".gradual-blur").forEach(orilla => orilla.remove());
    const selected = menu.querySelector("button.on");
    if (!cerrar) selected?.scrollIntoView({ block: "nearest", inline: "center" });
    resize({ trigger: boton, list: menu, selected, closing: cerrar }).finished.then(() => {
      if (estado.cerrar !== cerrar || activos.get(menu) !== estado) return;
      if (cerrar) return recoge(estado);
      caja.insertAdjacentHTML("beforeend", ORILLAS);
      const el = document.activeElement;
      if (el !== menu && menu.contains(el)) el.scrollIntoView({ block: "nearest" });
    }, () => {});
  }

  /** Entre columnas: en la de al lado, la que queda más cerca. */
  function alLado(lista, desde, origen, paso) {
    const y = b => b.getBoundingClientRect().top, columnas = [...new Set(lista.map(b => b.closest(".columna")))];
    const columna = columnas.at((columnas.indexOf(origen) + paso) % columnas.length);
    return lista.filter(b => columna.contains(b)).sort((a, b) => Math.abs(y(a) - y(desde)) - Math.abs(y(b) - y(desde)))[0];
  }

  const opcionesDe = menu => [...menu.querySelectorAll(":is(button, input):enabled:not([hidden])")];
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
      previo.caja.inert = true;
      previo.boton.setAttribute("aria-expanded", "false");
      transicion(previo, true);
    }
    if (!menu) return;
    muestra(null);
    const estado = activos.get(menu) || eleva(menu, ui.getBoundingClientRect().left);
    abierto = menu;
    activos.set(menu, estado);
    estado.caja.inert = false;
    // En su lugar, el menú releva al botón; al costado, los dos se ven.
    estado.control.classList.toggle("abierto", !estado.aparte);
    estado.boton.setAttribute("aria-expanded", "true");
    transicion(estado, false);
    if (teclado) enfoca(menu);
    else menu.focus({ preventScroll: true });
  }

  function limpia() {
    ctl.abort();
    for (const estado of activos.values()) recoge(estado);
  }
  const opciones = { signal: ctl.signal };
  signal.addEventListener("abort", limpia, opciones);
  addEventListener("resize", () => abre(null), opciones);
  addEventListener("pointerdown", e => {
    delete html.dataset.foco;
    if (!abierto) return;
    const { boton, caja } = activos.get(abierto);
    // Su botón lo cierra con el clic.
    if (!caja.contains(e.target) && !boton.contains(e.target)) abre(null, false, false);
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
      recoge(estado);
      if (boton.isConnected) enfocaBoton(boton);
      return;
    }
    const paso = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
    if (!paso && !["Home", "End"].includes(e.key)) return;
    if (e.target.closest?.("input,textarea,select,[contenteditable=true]")) return;
    e.preventDefault();
    const lista = opcionesDe(abierto), i = lista.indexOf(document.activeElement);
    const origen = lista[i]?.closest(".columna");
    if (origen && ["ArrowRight", "ArrowLeft"].includes(e.key)) return alLado(lista, lista[i], origen, paso)?.focus();
    const k = e.key === "Home" ? 0 : e.key === "End" ? -1 : i < 0 ? Math.min(0, paso) : (i + paso) % lista.length;
    lista.at(k)?.focus();
  }, opciones);
  addEventListener("wheel", e => {
    if (abierto && !abierto.contains(e.target)) abre(null, false, false);
  }, { ...opciones, passive: true });
  return { get abierto() { return abierto; }, abre };
}
