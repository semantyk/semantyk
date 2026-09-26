const SHELL = "[data-shell]";

/** Page sections share one radius. The smaller cells use it; they do not shrink it. */
function updateAdaptiveRadius() {
  const root = document.documentElement;
  const sources = [...document.querySelectorAll<HTMLElement>(SHELL)];
  if (!sources.length) {
    root.style.removeProperty("--r-adaptive");
    return;
  }

  const pct = parseFloat(getComputedStyle(root).getPropertyValue("--r-adaptive-pct"));
  if (!(pct > 0)) return;

  const radius = Math.min(
    ...sources.map((el) => Math.min(el.offsetWidth, el.offsetHeight) * pct),
  );
  root.style.setProperty("--r-adaptive", `${radius}px`);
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
