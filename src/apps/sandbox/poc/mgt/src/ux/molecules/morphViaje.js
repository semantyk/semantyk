const rect = el => el.getBoundingClientRect();
const px = n => `${n}px`;
const limita = (n, a, b) => Math.max(a, Math.min(n, b));
const caras = b => [...b.querySelectorAll(":scope > :is(i:not([hidden]),span,b)")];

function prepara(menu, sel, boton) {
  menu.tabIndex = -1;
  boton.dataset.slot = "select-trigger";
  menu.dataset.slot = "select-content";
  const nombre = sel.dataset.tit || boton.getAttribute("aria-label") || boton.dataset.tip;
  if (nombre && !menu.querySelector(":scope > .grupo,:scope > .tit")
      && !menu.querySelector(":scope > .sec > .regula")) {
    const titulo = document.createElement("span");
    titulo.className = "tit";
    titulo.setAttribute("role", "presentation");
    titulo.textContent = nombre;
    menu.prepend(titulo);
  }
  for (const b of menu.querySelectorAll("button")) {
    b.tabIndex = -1;
    b.dataset.slot = "select-item";
    for (const nodo of [...b.childNodes]) {
      if (nodo.nodeType !== Node.TEXT_NODE || !nodo.data.trim()) continue;
      const lab = document.createElement("span");
      lab.className = "lab";
      lab.textContent = nodo.data.trim();
      nodo.replaceWith(lab);
    }
  }
}

function eleva(menu, margen) {
  const control = menu.parentElement, boton = control.firstElementChild;
  const origen = rect(control), css = getComputedStyle(control);
  function eje(pos, largo, total) {
    const resto = total - largo - pos;
    return Math.abs(pos - resto) <= Math.max(8, largo / 2) ? .5 : pos < resto ? 0 : 1;
  }
  const x = control.closest("#formas,#marca") ? 0
    : control.closest("#rail-der") ? 1 : eje(origen.left, origen.width, innerWidth);
  const y = eje(origen.top, origen.height, innerHeight);
  const fondo = control.id === "mf" ? rect(document.getElementById("formas")).top : innerHeight;
  const max = y === 0 ? fondo - origen.top - margen
    : y === 1 ? origen.bottom - margen : innerHeight - 2 * margen;
  const inicio = {
    left: px(origen.left), top: px(origen.top), width: px(origen.width), height: px(origen.height),
    borderRadius: Math.abs(origen.width - origen.height) <= 1 ? px(origen.height / 2) : css.borderTopLeftRadius,
    cornerShape: css.cornerShape,
  };
  const anidado = control.closest(".forma");
  const sel = anidado ? control.cloneNode(false) : control;
  const hueco = anidado ? control : document.createElement("span");
  if (anidado) sel.append(menu);
  else {
    hueco.style.width = px(origen.width);
    hueco.style.height = px(origen.height);
    if (css.position === "absolute") hueco.style.position = "absolute";
    control.before(hueco);
  }
  hueco.classList.add("morph-hueco");
  const estilos = [sel, menu].map(el => el.style.cssText);
  document.body.append(sel);
  menu.dueno = boton;
  prepara(menu, sel, boton);
  sel.classList.add("suelto", "abierto");
  menu.classList.add("abierto");
  boton.setAttribute("aria-expanded", "true");

  const esRegula = !!menu.querySelector(":scope > .sec > .regula");
  const natural = rect(menu);
  const ancho = Math.min(innerWidth - 2 * margen,
    Math.max(origen.width, esRegula ? natural.width : menu.scrollWidth + 2));
  let alto = Math.min(esRegula ? natural.height : Math.ceil(natural.height), Math.max(0, max));
  const pos = (p, k, a, b, total) => px(limita(p + k * (a - b), margen, total - margen - b));
  const caja = {
    left: pos(origen.left, x, origen.width, ancho, innerWidth),
    top: pos(origen.top, y, origen.height, alto, innerHeight),
    width: px(ancho), height: px(alto),
  };
  Object.assign(sel.style, caja);
  menu.style.width = caja.width;
  menu.style.height = caja.height;
  if (menu.scrollHeight > menu.clientHeight + 1) {
    const cs = getComputedStyle(menu);
    const padT = parseFloat(cs.paddingTop) || 0, padB = parseFloat(cs.paddingBottom) || 0;
    const box = rect(menu), limit = box.bottom - padB;
    let corte = box.top + padT, siguiente = null;
    for (const el of menu.querySelectorAll(":scope > :is(button,.grupo,.tit), :scope > .sec > :is(button,.regula)")) {
      const r = rect(el);
      if (r.height < 1) continue;
      if (r.bottom <= limit + 0.75) corte = Math.max(corte, r.bottom);
      else if (!siguiente && r.top < box.bottom) siguiente = r;
    }
    let snapped = Math.ceil(corte - box.top + padB);
    if (siguiente) snapped = Math.min(snapped, siguiente.top - box.top);
    if (snapped > padT + padB && snapped < alto) {
      alto = snapped;
      caja.height = px(alto);
      caja.top = pos(origen.top, y, origen.height, alto, innerHeight);
      sel.style.height = caja.height;
      sel.style.top = caja.top;
      menu.style.height = caja.height;
    }
  }
  return { sel, menu, boton, hueco, estilos, origen, inicio, caja, pistas: [], copias: [] };
}

function centro(el, caja) {
  const r = rect(el);
  return { x: r.left + r.width / 2 - caja.left, y: r.top + r.height / 2 - caja.top,
    ancho: r.width, alto: r.height };
}

function viaje({ sel, menu, boton, copias }, caja, anima) {
  const opcion = menu.querySelector("button.on");
  const opciones = opcion ? caras(opcion) : [], base = rect(boton);
  const piezas = caras(boton).map(de => {
    const icono = de.matches("i");
    const a = opciones.find(el => el.matches("i") === icono);
    return { de, a, icono, inicio: centro(de, base), fin: a && centro(a, caja) };
  });
  const texto = piezas.find(p => !p.icono && p.fin);
  for (const { de, a, icono, inicio, fin } of piezas) {
    const distinto = a && (icono ? a.className !== de.className : a.textContent !== de.textContent);
    function destino(eje, largo, tamano) {
      const punto = fin || texto?.fin;
      if (!punto) return px(inicio[eje]);
      const delta = fin ? 0 : inicio[eje] - texto.inicio[eje];
      const borde = px(tamano / 2 + 1);
      return `clamp(${borde}, ${100 * punto[eje] / largo}% + ${px(delta)}, 100% - ${borde})`;
    }
    const llega = {
      left: destino("x", caja.width, inicio.ancho),
      top: destino("y", caja.height, inicio.alto),
    };
    const ruta = [
      { left: px(inicio.x), top: px(inicio.y) },
      { ...llega, offset: .18 }, llega,
    ];
    function copia(el, opacidad) {
      const clon = el.cloneNode(true);
      clon.classList.add("viaje");
      clon.setAttribute("aria-hidden", "true");
      sel.append(clon);
      copias.push(clon);
      anima(clon, ruta);
      if (opacidad) anima(clon, { opacity: opacidad });
    }
    copia(de, !a || distinto ? [1, 0] : null);
    if (distinto) copia(a, [0, 1]);
    if (a) a.classList.add("viajando");
  }
}

export { eleva, viaje, rect };
