export function instalaFundido(HS) {
  let salida, entrada = true;
  const html = document.documentElement;
  const fondo = () => getComputedStyle(html).getPropertyValue("--bg").trim();

  function foto(vacia = false) {
    const capa = document.createElement("div");
    capa.className = "cuadro-mgt";
    capa.style.backgroundColor = fondo();
    capa.style.opacity = "1";
    capa.setAttribute("aria-hidden", "true");
    const plano = !vacia && !HS.enFondo() ? HS.ESCENA.captura() : null;
    if (plano) capa.append(plano);
    const svg = plano && HS.s.hasChildNodes() ? HS.s.cloneNode(true) : null;
    if (svg) {
      svg.removeAttribute("id");
      capa.append(svg);
    }
    return { capa, plano, svg, raster: null };
  }

  function prepara(f) {
    if (!f.svg) return;
    const svg = f.svg.cloneNode(true);
    svg.setAttribute("width", f.plano.width);
    svg.setAttribute("height", f.plano.height);
    const defs = document.createElementNS(svg.namespaceURI, "defs");
    defs.append(HS.$("fx").firstElementChild.cloneNode(true));
    svg.prepend(defs);
    const datos = new XMLSerializer().serializeToString(svg);
    const url = URL.createObjectURL(new Blob([datos], { type: "image/svg+xml;charset=utf-8" }));
    const image = new Image();
    image.src = url;
    f.lista = image.decode().then(() => { f.raster = image; }).finally(() => URL.revokeObjectURL(url));
    f.lista.catch(() => {});
  }

  function pinta(ctx, { capa, plano, raster }, w, h) {
    ctx.fillStyle = capa.style.backgroundColor;
    ctx.fillRect(0, 0, w, h);
    if (plano) ctx.drawImage(plano, 0, 0, w, h);
    if (raster) ctx.drawImage(raster, 0, 0, w, h);
  }

  function mezcla(actual, anterior, peso) {
    const plano = document.createElement("canvas");
    plano.width = HS.cv.width;
    plano.height = HS.cv.height;
    const ctx = plano.getContext("2d");
    const { width: w, height: h } = plano;
    pinta(ctx, actual, w, h);
    if (peso > 0) {
      const previo = document.createElement("canvas");
      previo.width = w;
      previo.height = h;
      pinta(previo.getContext("2d"), anterior, w, h);
      ctx.globalAlpha = peso;
      ctx.drawImage(previo, 0, 0);
    }
    actual.capa.replaceChildren(plano);
    return { capa: actual.capa, plano, svg: null, raster: null };
  }

  function quita() {
    salida?.capa.remove();
    salida = null;
  }

  function muestra(f, duracion) {
    quita();
    f.capa.id = "repVieja";
    HS.s.after(f.capa);
    salida = Object.assign(f, { duracion, inicio: null });
  }

  HS.iniciaFundido = () => muestra(foto(true), 1000);
  HS.avanzaFundido = ahora => {
    if (!salida) return;
    salida.inicio ??= ahora;
    const t = Math.min(1, (ahora - salida.inicio)/salida.duracion);
    const a = HS.ease(Math.max(0, t));
    if (entrada) html.style.setProperty("--apa", String(a));
    if (t >= 1) {
      entrada = false;
      html.classList.add("mgt-listo");
      html.style.removeProperty("--apa");
      quita();
    } else salida.capa.style.opacity = String(1-a);
  };

  function aplica(cambia) {
    cambia();
    for (const lista of [HS.I1, HS.FC, HS.TC, HS.DC])
      for (const F of lista) if (F.gone) F.d = F.o = 0;
  }

  HS.conFunde = cambia => {
    if (HS.signal.aborted) return;
    if (HS.capturando || entrada || !HS.ESCENA) { aplica(cambia); return; }

    const anterior = salida;
    if (anterior?.capa.style.opacity === "1") {
      aplica(cambia);
      return;
    }
    const actual = foto();
    prepara(actual);
    aplica(cambia);
    if (!anterior) {
      muestra(actual, 500);
      return;
    }

    const completa = () => {
      HS.capturando = false;
      if (HS.signal.aborted) return;
      const peso = salida === anterior ? +anterior.capa.style.opacity : 0;
      muestra(mezcla(actual, anterior, peso), 500);
    };
    if ((!anterior.lista || anterior.raster) && (!actual.lista || actual.raster)) completa();
    else {
      HS.capturando = true;
      Promise.all([anterior.lista, actual.lista]).then(completa, error => {
        if (HS.signal.aborted) return;
        console.warn("No se pudo componer el SVG saliente", error);
        HS.capturando = false;
        if (salida === anterior) {
          anterior.capa.removeAttribute("id");
          actual.capa.append(anterior.capa);
          salida = null;
        }
        muestra(actual, 500);
      });
    }
  };
  HS.signal.addEventListener("abort", quita, { once: true });
}
