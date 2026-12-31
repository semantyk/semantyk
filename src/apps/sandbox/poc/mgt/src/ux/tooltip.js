/** El control que necesita explicarse: con su menú abierto o su nombre a la vista, se explica solo. */
const conTip = nodo => {
  const el = nodo.closest?.("[data-tip]:not([aria-expanded=true])");
  return el && el.textContent.trim() !== el.dataset.tip ? el : null;
};

export function crearTooltip(signal) {
  const tip = document.createElement("ul");
  tip.id = "tip";
  tip.className = "tip";
  tip.setAttribute("role", "tooltip");
  document.body.append(tip);
  let ancla = null, pulsado = false;

  function linea(valor) {
    const li = document.createElement("li");
    if (Array.isArray(valor)) {
      const b = document.createElement("b");
      b.textContent = valor[0];
      li.append(b, ": " + valor[1]);
    } else li.textContent = valor;
    return li;
  }

  function muestra(el) {
    if (ancla && ancla !== el) {
      ancla.removeAttribute("aria-describedby");
      ancla.style.removeProperty("anchor-name");
    }
    ancla = el;
    if (!el || signal.aborted) {
      tip.className = "tip";
      return;
    }
    const lado = el.closest("#inicio,#mf,#formas") ? "der"
      : el.closest("#rail-der") ? "izq"
      : el.closest("#esp") ? "arriba" : "abajo";
    const lineas = el.lineas?.() ?? [el.dataset.tip];
    tip.replaceChildren(...lineas.map(linea));
    el.setAttribute("aria-describedby", tip.id);
    el.style.setProperty("anchor-name", "--tip");
    tip.className = `tip on ${lado}${lineas.length > 1 ? " varias" : ""}${el.closest(".button-group,.forma.espacio") ? " grupo" : ""}`;
  }

  const oculta = () => muestra(null);
  const libre = () => { pulsado = false; };
  const captura = { signal, capture: true };
  addEventListener("pointerover", e => {
    if (pulsado || e.pointerType !== "mouse") return;
    const el = conTip(e.target);
    if (el !== ancla) muestra(el);
  }, { signal });
  addEventListener("pointerout", e => { if (!e.relatedTarget) oculta(); }, { signal });
  addEventListener("pointerdown", () => { pulsado = true; oculta(); }, captura);
  for (const tipo of ["pointerup", "pointercancel", "pointermove"]) addEventListener(tipo, libre, captura);
  addEventListener("keydown", e => { if (e.key === "Escape") oculta(); }, { signal });
  addEventListener("focusin", e => {
    const el = conTip(e.target);
    if (el?.matches(":focus-visible")) muestra(el);
  }, { signal });
  addEventListener("focusout", oculta, { signal });
  signal.addEventListener("abort", () => { oculta(); tip.remove(); }, { once: true });
  return { muestra, get tipDe() { return ancla; } };
}
