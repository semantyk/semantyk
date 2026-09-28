import { applyTheme, type Theme } from "@semantyk/ux/lib/theme";

export function paintTheme(theme: Theme) {
  const root = document.documentElement;
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (root.dataset.theme === theme || reduce || typeof document.startViewTransition !== "function") {
    applyTheme(theme);
    return;
  }
  root.classList.add("theme-swap");
  const transition = document.startViewTransition(() => applyTheme(theme));
  // A skipped transition (e.g. hidden tab) rejects `ready`; the theme is still applied.
  transition.ready.catch(() => undefined);
  transition.finished.finally(() => root.classList.remove("theme-swap"));
}
