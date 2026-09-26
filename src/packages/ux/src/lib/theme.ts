export type Theme = "light" | "dark";

export const DARK_SCHEME_QUERY = "(prefers-color-scheme: dark)";

function isBrowser() {
  return typeof document !== "undefined";
}

/** Resolved theme from the OS color scheme. */
export function systemTheme(): Theme {
  if (!isBrowser()) return "light";
  return window.matchMedia(DARK_SCHEME_QUERY).matches ? "dark" : "light";
}

/** Notifies on OS color-scheme changes; returns the unsubscribe function. */
export function subscribeSystemTheme(onChange: () => void) {
  const query = window.matchMedia(DARK_SCHEME_QUERY);
  query.addEventListener("change", onChange);
  return () => query.removeEventListener("change", onChange);
}

export function applyTheme(theme: Theme) {
  if (!isBrowser()) return;
  const root = document.documentElement;
  root.dataset.theme = theme;
  root.classList.toggle("dark", theme === "dark");
}

export function nextTheme(theme: Theme): Theme {
  return theme === "dark" ? "light" : "dark";
}
