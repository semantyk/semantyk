import { DIS } from "../../data/visual.ts";

/** Cambia el ícono de un botón: el que se va se disuelve mientras aparece el nuevo. Sin clase, lo oculta. */
export function fundeIcono(btn, clase = "") {
  const i = btn?.querySelector(":scope > i:not(.icono-sale)");
  if (!i || clase === (i.hidden ? "" : i.className)) return;
  const funde = (el, opacity) => el.animate({ opacity }, { duration: DIS * 1000, easing: "ease" }).finished;
  btn.querySelector(":scope > .icono-sale")?.remove();
  if (!i.hidden) {
    const sale = i.cloneNode();
    sale.classList.add("icono-sale");
    Object.assign(sale.style, { left: `${i.offsetLeft}px`, top: `${i.offsetTop}px` });
    btn.append(sale);
    funde(sale, [1, 0]).then(() => sale.remove(), () => {});
  }
  const primero = !i.className;
  i.hidden = !clase;
  if (!clase) return;
  i.className = clase;
  // El primero no reemplaza a nadie: ya está ahí.
  if (!primero) funde(i, [0, 1]).catch(() => {});
}

export function ponCara(boton, texto, icono) {
  fundeIcono(boton, icono ? `ti ti-${icono}` : "");
  boton.querySelector("span").textContent = texto;
}
