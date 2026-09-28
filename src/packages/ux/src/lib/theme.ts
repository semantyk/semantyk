/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `theme.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the `theme.ts` module.

@created: 2026-09-28 10:20
@modified: 2026-09-28 10:20

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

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
