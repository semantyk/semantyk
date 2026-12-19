const SIDE = { der: "right", izq: "left", arriba: "top", abajo: "bottom" };

export function crearTooltip(signal) {
  const tip = document.createElement("ul");
  tip.id = "tip";
  tip.className = "tip";
  tip.dataset.slot = "tooltip-content";
  tip.dataset.side = "bottom";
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
      ancla.removeAttribute("data-popup-open");
    }
    ancla = el;
    if (!el || signal.aborted) {
      tip.className = "tip";
      tip.dataset.slot = "tooltip-content";
      tip.dataset.side = "bottom";
      tip.removeAttribute("data-open");
      tip.style.removeProperty("--tipx");
      return;
    }
    const lado = el.closest("#inicio,#pM,#formas") ? "der"
      : el.closest("#rail-der") ? "izq"
      : el.closest("#esp") ? "arriba" : "abajo";
    const lineas = el.lineas?.() ?? [el.dataset.tip];
    tip.replaceChildren(...lineas.map(linea));
    el.setAttribute("aria-describedby", tip.id);
    el.setAttribute("data-popup-open", "");
    el.style.setProperty("anchor-name", "--tip");
    const panel = el.closest(".panel,.forma.espacio");
    let extra = 0;
    if (panel && panel !== el) {
      const bg = getComputedStyle(panel).backgroundColor;
      const capsula = panel.classList.contains("forma") || (bg && bg !== "transparent" && bg !== "rgba(0, 0, 0, 0)");
      if (capsula) {
        const pr = panel.getBoundingClientRect(), er = el.getBoundingClientRect();
        extra = lado === "der" ? Math.max(0, pr.right - er.right)
          : lado === "izq" ? Math.max(0, er.left - pr.left)
          : lado === "arriba" ? Math.max(0, er.top - pr.top)
          : Math.max(0, pr.bottom - er.bottom);
      }
    }
    tip.style.setProperty("--tipx", `${extra}px`);
    tip.dataset.slot = "tooltip-content";
    tip.dataset.side = SIDE[lado] || "bottom";
    tip.setAttribute("data-open", "");
    tip.className = `tip on ${lado}${lineas.length > 1 ? " varias" : ""}`;
  }

  const oculta = () => muestra(null);
  const libre = () => { pulsado = false; };
  const captura = { signal, capture: true };
  addEventListener("pointerover", e => {
    if (pulsado || e.pointerType !== "mouse") return;
    const el = e.target.closest?.("[data-tip]") ?? null;
    if (el !== ancla) muestra(el);
  }, { signal });
  addEventListener("pointerout", e => { if (!e.relatedTarget) oculta(); }, { signal });
  addEventListener("pointerdown", () => { pulsado = true; oculta(); }, captura);
  for (const tipo of ["pointerup", "pointercancel", "pointermove"]) addEventListener(tipo, libre, captura);
  addEventListener("keydown", e => { if (e.key === "Escape") oculta(); }, { signal });
  addEventListener("focusin", e => {
    const el = e.target.closest?.("[data-tip]");
    if (el?.matches(":focus-visible")) muestra(el);
  }, { signal });
  addEventListener("focusout", oculta, { signal });
  signal.addEventListener("abort", () => { oculta(); tip.remove(); }, { once: true });
  return { muestra, get tipDe() { return ancla; } };
}
