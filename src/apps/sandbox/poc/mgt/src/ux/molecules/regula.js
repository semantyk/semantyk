const num = (el, key, fallback) => {
  const n = Number(el.dataset[key]);
  return Number.isFinite(n) ? n : fallback;
};
const horiz = el => el.dataset.orientation === "horizontal";

function pinta(el) {
  const min = num(el, "min", 0), max = num(el, "max", 100);
  const value = num(el, "value", min), span = max - min || 1;
  const pct = Math.max(0, Math.min(1, (value - min) / span)) * 100 + "%";
  const range = el.querySelector('[data-slot="slider-range"]');
  const thumb = el.querySelector('[data-slot="slider-thumb"]');
  const h = horiz(el);
  if (range) {
    range.style[h ? "width" : "height"] = pct;
    range.style[h ? "height" : "width"] = "";
  }
  if (thumb) {
    thumb.style[h ? "left" : "bottom"] = pct;
    thumb.style[h ? "bottom" : "left"] = "";
    thumb.setAttribute("aria-valuenow", String(value));
    thumb.setAttribute("aria-valuemin", String(min));
    thumb.setAttribute("aria-valuemax", String(max));
  }
}

function arma(el) {
  if (el.querySelector('[data-slot="slider-control"]')) return;
  el.dataset.slot = "slider";
  el.dataset.orientation = horiz(el) ? "horizontal" : "vertical";
  el.innerHTML = `<div data-slot="slider-control"><div data-slot="slider-track"><div data-slot="slider-range"></div></div><div data-slot="slider-thumb" role="slider" tabindex="0"></div></div>`;
  const label = el.getAttribute("aria-label");
  if (label) el.querySelector('[data-slot="slider-thumb"]').setAttribute("aria-label", label);
}

function valorDesdePuntero(el, clientX, clientY) {
  const box = el.querySelector('[data-slot="slider-track"]').getBoundingClientRect();
  const min = num(el, "min", 0), max = num(el, "max", 100), step = num(el, "step", 1);
  const pct = horiz(el)
    ? box.width <= 0 ? 0 : (clientX - box.left) / box.width
    : box.height <= 0 ? 0 : 1 - (clientY - box.top) / box.height;
  let v = min + Math.max(0, Math.min(1, pct)) * (max - min);
  if (step > 0) v = Math.round(v / step) * step;
  const decimals = String(step).includes(".") ? String(step).split(".")[1].length : 0;
  return Number(v.toFixed(decimals));
}

function asigna(el, v, dispara) {
  const min = num(el, "min", 0), max = num(el, "max", 100);
  const next = Math.max(min, Math.min(max, v));
  if (String(next) === el.dataset.value) { pinta(el); return; }
  el.dataset.value = String(next);
  pinta(el);
  if (dispara) el.dispatchEvent(new Event("input", { bubbles: true }));
}

export function montaRegula(el) {
  if (!el) return null;
  if (el._regula) return el;
  arma(el);
  if (el.dataset.value == null) el.dataset.value = String(num(el, "min", 0));
  pinta(el);
  const thumb = el.querySelector('[data-slot="slider-thumb"]');
  let arrastre = false;
  const setDesde = e => asigna(el, valorDesdePuntero(el, e.clientX, e.clientY), true);
  const onMove = e => {
    if (!arrastre || el.dataset.disabled === "true") return;
    e.preventDefault();
    setDesde(e);
  };
  const onUp = () => {
    if (!arrastre) return;
    arrastre = false;
    el.classList.remove("dragging");
    removeEventListener("pointermove", onMove);
    removeEventListener("pointerup", onUp);
    removeEventListener("pointercancel", onUp);
  };
  el.querySelector('[data-slot="slider-control"]').addEventListener("pointerdown", e => {
    if (el.dataset.disabled === "true" || e.button !== 0) return;
    e.preventDefault();
    arrastre = true;
    el.classList.add("dragging");
    thumb.focus({ preventScroll: true });
    setDesde(e);
    addEventListener("pointermove", onMove);
    addEventListener("pointerup", onUp);
    addEventListener("pointercancel", onUp);
  });
  const paso = { ArrowUp: 1, ArrowRight: 1, ArrowDown: -1, ArrowLeft: -1, PageUp: 10, PageDown: -10 };
  thumb.addEventListener("keydown", e => {
    if (el.dataset.disabled === "true") return;
    const step = num(el, "step", 1), cur = num(el, "value", 0);
    let next = cur;
    if (e.key in paso) next = cur + paso[e.key] * step;
    else if (e.key === "Home") next = num(el, "min", 0);
    else if (e.key === "End") next = num(el, "max", 100);
    else return;
    e.preventDefault();
    asigna(el, next, true);
  });
  Object.defineProperties(el, {
    value: { get: () => el.dataset.value ?? "", set: v => asigna(el, Number(v), false), configurable: true },
    disabled: {
      get: () => el.dataset.disabled === "true",
      set: v => {
        const off = !!v;
        el.dataset.disabled = String(off);
        el.classList.toggle("disabled", off);
        thumb.tabIndex = off ? -1 : 0;
        thumb.setAttribute("aria-disabled", String(off));
      },
      configurable: true,
    },
  });
  const setAttr = el.setAttribute.bind(el);
  el.setAttribute = (name, value) => {
    setAttr(name, value);
    if (name === "aria-label" || name === "aria-valuetext") thumb.setAttribute(name, value);
  };
  el._regula = true;
  return el;
}
