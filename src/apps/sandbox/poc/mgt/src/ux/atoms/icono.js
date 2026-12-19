export function fundeIcono(btn, clase) {
  if (!btn) return;
  const i = [...btn.children].find(el => el.matches("i") && !el.classList.contains("icono-sale"));
  if (!i) return;
  const next = !clase ? "" : clase.startsWith("ti") ? clase : `ti ti-${clase}`;
  const show = !!next;
  if (!show && i.hidden) return;
  if (show && !i.hidden && i.className === next) return;
  if (!btn.dataset.iconoListo) {
    i.hidden = !show;
    if (show) i.className = next;
    btn.dataset.iconoListo = "1";
    return;
  }
  const css = getComputedStyle(document.documentElement);
  const mor = css.getPropertyValue("--mor").trim();
  const easing = css.getPropertyValue("--e").trim();
  const duration = parseFloat(mor) * (mor.endsWith("ms") ? 1 : 1000);
  btn.querySelectorAll(":scope > i.icono-sale").forEach(n => n.remove());
  i.getAnimations?.().forEach(a => a.cancel());
  const sale = () => {
    const n = i.cloneNode(true);
    n.classList.add("icono-sale");
    n.hidden = false;
    n.removeAttribute("hidden");
    const ir = i.getBoundingClientRect(), br = btn.getBoundingClientRect();
    Object.assign(n.style, {
      position: "absolute",
      left: `${ir.left - br.left}px`,
      top: `${ir.top - br.top}px`,
      width: `${ir.width || 0}px`,
      height: `${ir.height || 0}px`,
      margin: "0",
      pointerEvents: "none",
    });
    btn.append(n);
    n.animate({ opacity: [1, 0] }, { duration, easing, fill: "forwards" })
      .finished.then(() => n.remove(), () => {});
  };
  if (!show) {
    sale();
    i.hidden = true;
    return;
  }
  if (!i.hidden) sale();
  i.hidden = false;
  i.className = next;
  i.animate({ opacity: [0, 1] }, { duration, easing, fill: "forwards" })
    .finished.then(() => i.style.removeProperty("opacity"), () => {});
}

export function ponCara(boton, texto, icono) {
  fundeIcono(boton, icono ? `ti ti-${icono}` : "");
  boton.querySelector("span").textContent = texto;
}
