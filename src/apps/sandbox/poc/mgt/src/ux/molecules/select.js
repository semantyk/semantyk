import { opcion } from "../atoms/boton.js";
import { ponRegula } from "./regula.js";

export function selector(HS, btn, menu, elige, prepara) {
  btn.setAttribute("aria-expanded", "false");
  btn.onclick = e => {
    if (HS.morph.abierto === menu) return HS.abre(null);
    prepara?.();
    HS.abre(menu, !e.detail);
  };
  if (!elige) return;
  menu.onclick = e => {
    const opcion = e.target.closest("button:enabled");
    if (!opcion) return;
    menu.querySelector(".on")?.classList.remove("on");
    opcion.classList.add("on");
    elige(opcion.dataset);
    HS.abre(null);
  };
}

export function marca(menu, k, v) {
  menu.querySelectorAll("button").forEach(b => {
    const elegido = b.dataset[k] === String(v);
    b.classList.toggle("on", elegido);
    b.setAttribute("role", "menuitemradio");
    b.setAttribute("aria-checked", String(elegido));
  });
}

/** Un botón que elige una de sus opciones, `[nombre, ícono]`, y muestra su ícono. Sin título, también su nombre. */
export function eleccion(HS, id, clave, titulo, opciones, elige) {
  const [boton, menu] = HS.$(id).children;
  menu.innerHTML = opciones.map(([nombre, icono], k) =>
    opcion(`data-${clave}="${k}"`, nombre, icono)).join("");
  selector(HS, boton, menu, d => elige(+d[clave]));
  return k => {
    HS.fundeIcono(boton, "ti ti-" + opciones[k][1]);
    HS.rotula(boton, titulo ?? opciones[k][0]);
    marca(menu, clave, k);
  };
}

/** Qué tan cerca se pega a un extremo o a la mitad, en parte del recorrido. */
const IMAN = 0.04;

/** Un botón que abre un deslizador desde 0. Devuelve cómo ponerlo. */
export function deslizador(HS, id, titulo, cambia) {
  const [boton, menu] = HS.$(id).children, rango = menu.querySelector(".regula");
  const pon = valor => {
    ponRegula(rango, valor);
    rango.setAttribute("aria-valuetext", Math.round(rango.value / rango.max * 100) + " %");
  };
  selector(HS, boton, menu);
  rango.oninput = () => {
    // Con el teclado no: no lo dejaría salir.
    const fijo = rango.matches(":active") && [0, .5, 1].find(k => Math.abs(rango.value / rango.max - k) <= IMAN);
    pon(Number.isFinite(fijo) ? fijo * rango.max : rango.value);
    cambia(+rango.value);
  };
  return (valor, activo) => {
    rango.disabled = !activo;
    pon(valor);
    HS.apaga(boton, menu, activo);
    if (activo) HS.rotula(boton, titulo);
  };
}
