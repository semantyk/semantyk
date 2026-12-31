const rect = el => el.getBoundingClientRect();
const px = n => `${n}px`;
const limita = (n, a, b) => Math.max(a, Math.min(n, b));

function prepara(menu, control, boton) {
  menu.tabIndex = -1;
  const nombre = control.dataset.tit || boton.getAttribute("aria-label") || boton.dataset.tip;
  if (nombre && !menu.querySelector(".grupo,.tit")
      && !menu.querySelector(":scope > .regula")) {
    const titulo = document.createElement("span");
    titulo.className = "tit";
    titulo.setAttribute("role", "presentation");
    titulo.textContent = nombre;
    menu.prepend(titulo);
  }
  for (const b of menu.querySelectorAll("button")) {
    b.tabIndex = -1;
    for (const nodo of [...b.childNodes]) {
      if (nodo.nodeType !== Node.TEXT_NODE || !nodo.data.trim()) continue;
      const lab = document.createElement("span");
      lab.textContent = nodo.data.trim();
      nodo.replaceWith(lab);
    }
  }
}

/** Lleva el menú a una caja sobre la página: en el lugar de su botón o, si es un deslizador, al costado. El botón no se mueve. */
export function eleva(menu, margen) {
  const control = menu.parentElement, boton = control.firstElementChild;
  const aparte = !!menu.querySelector(".regula");
  const caja = document.createElement("div"), estilos = menu.style.cssText;
  caja.className = "suelto";
  prepara(menu, control, boton);
  menu.classList.add("abierto");
  caja.append(menu);
  document.body.append(caja);

  // Con una sola fila mediría lo que un grupo: eso es lo que se centra en el botón, esté suelto o en un grupo.
  const { left, top, width, height } = rect(boton), orilla = parseFloat(getComputedStyle(menu).paddingLeft);
  const aire = orilla + ((menu.querySelector("button:not(.columna *)")?.offsetHeight ?? height) - height) / 2;
  const origen = new DOMRect(left - aire, top - aire, width + 2 * aire, height + 2 * aire);
  // Hacia dónde crece: 0, desde el inicio; 1, desde el final; .5, desde el centro.
  const eje = (pos, largo, total) => {
    const resto = total - largo - pos;
    return Math.abs(pos - resto) <= Math.max(8, largo / 2) ? .5 : pos < resto ? 0 : 1;
  };
  const x = control.closest("#formas,#mf") ? 0
    : control.closest("#rail-der") ? 1 : eje(origen.left, origen.width, innerWidth);
  const y = aparte ? .5 : eje(origen.top, origen.height, innerHeight);
  const max = y === 0 ? innerHeight - origen.top - margen
    : y === 1 ? origen.bottom - margen : innerHeight - 2 * margen;
  const natural = rect(menu);
  const ancho = Math.min(innerWidth - 2 * margen, aparte ? natural.width : Math.max(origen.width, natural.width));
  const alto = Math.min(natural.height, Math.max(0, max));
  const pos = (p, k, a, b, total) => limita(p + k * (a - b), margen, total - margen - b);
  const hueco = 2 * orilla;
  Object.assign(caja.style, {
    left: px(!aparte ? pos(origen.left, x, origen.width, ancho, innerWidth)
      : x === 1 ? origen.left - hueco - ancho : origen.right + hueco),
    top: px(pos(origen.top, y, origen.height, alto, innerHeight)),
    width: px(ancho), height: px(alto),
  });
  Object.assign(menu.style, { width: px(ancho), height: px(alto) });
  return { menu, boton, control, caja, estilos, aparte };
}
