/** Lo que tarda en irse el dibujo anterior, en ms. */
const DURA = 500;

export function instalaFundido(HS) {
  let salida, entrada = true;

  /** El dibujo como está ahora. */
  function foto() {
    const capa = document.createElement("div");
    capa.className = "cuadro-mgt";
    capa.setAttribute("aria-hidden", "true");
    if (HS.enFondo()) return capa;
    const letras = HS.s.cloneNode(true);
    letras.removeAttribute("id");
    capa.append(HS.ESCENA.captura(), letras);
    return capa;
  }

  // Al entrar, todo se enfoca detrás de un vidrio: difuminar a los controles rompería el suyo.
  // Espera a la fuente de los íconos: sin ella serían cuadros vacíos.
  HS.iniciaFundido = async () => {
    await document.fonts.ready;
    if (HS.signal.aborted) return;
    const vidrio = document.createElement("div");
    vidrio.className = "entrada";
    HS.s.after(vidrio);
    vidrio.addEventListener("animationend", () => { entrada = false; vidrio.remove(); }, { once: true });
    HS.signal.addEventListener("abort", () => vidrio.remove(), { once: true });
    document.documentElement.classList.add("mgt-listo");
  };

  function aplica(cambia) {
    cambia();
    for (const lista of [HS.I1, HS.FC, HS.TC, HS.DC])
      for (const F of lista) if (F.gone) F.d = F.o = 0;
  }

  /** Cambia el dibujo: el anterior se disuelve encima del nuevo. */
  HS.conFunde = cambia => {
    if (HS.signal.aborted) return;
    if (entrada || !HS.ESCENA) return aplica(cambia);
    const capa = foto();
    // Si otro todavía se estaba yendo, se va con éste, tal como iba.
    if (salida) {
      salida.pause();
      capa.append(salida.effect.target);
    }
    aplica(cambia);
    HS.s.after(capa);
    const animacion = salida = capa.animate({ opacity: [1, 0] }, { duration: DURA, easing: "ease-in-out" });
    animacion.finished.then(() => {
      capa.remove();
      if (salida === animacion) salida = null;
    }, () => {});
  };
  HS.signal.addEventListener("abort", () => salida?.effect.target.remove(), { once: true });
}
