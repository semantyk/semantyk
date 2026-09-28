const SHELL = "[data-shell]";
/** φ⁻¹. Una sección más baja que esto, frente a la mayor, usa el radio y no lo define. */
const SHARE = 2 / (1 + Math.sqrt(5));

/** Page sections share one radius. A short section uses it; it does not shrink it. */
function updateAdaptiveRadius() {
  const root = document.documentElement;
  const sources = [...document.querySelectorAll<HTMLElement>(SHELL)];
  if (!sources.length) {
    root.style.removeProperty("--r-adaptive");
    return;
  }

  const pct = parseFloat(getComputedStyle(root).getPropertyValue("--r-adaptive-pct"));
  if (!(pct > 0)) return;

  const sides = sources.map((el) => Math.min(el.offsetWidth, el.offsetHeight));
  const largest = Math.max(...sides);
  const defining = sides.filter((side) => side >= largest * SHARE);
  const basis = Math.min(...(defining.length ? defining : sides));
  root.style.setProperty("--r-adaptive", `${basis * pct}px`);
}

/** Keeps `--r-adaptive` in sync with the current `[data-shell]` sections; returns the cleanup. */
export function trackAdaptiveRadius() {
  updateAdaptiveRadius();
  const observer = new ResizeObserver(updateAdaptiveRadius);
  for (const el of document.querySelectorAll(SHELL)) observer.observe(el);

  return () => {
    observer.disconnect();
    document.documentElement.style.removeProperty("--r-adaptive");
  };
}
