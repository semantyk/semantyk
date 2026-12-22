/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `theme.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file reads the system theme and applies a manual choice.

@created: 2026-09-28 10:20
@modified: 2026-09-29 10:10

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

export type Theme = "light" | "dark";

const DARK_SCHEME_QUERY = "(prefers-color-scheme: dark)";

function isBrowser() {
  return typeof document !== "undefined";
}

/** Resolved theme from the system color scheme. */
export function systemTheme(): Theme {
  if (!isBrowser()) return "light";
  return window.matchMedia(DARK_SCHEME_QUERY).matches ? "dark" : "light";
}

/**
 * Safari 27.2 keeps the used background and color of html/body from first paint
 * after light-dark() tokens change. Recreating the body box refreshes them.
 */
export function restyleThemeColors() {
  if (!isBrowser() || !document.body) return;
  const x = window.scrollX;
  const y = window.scrollY;
  const body = document.body;
  const previous = body.style.display;
  body.style.display = "none";
  void body.offsetHeight;
  body.style.display = previous;
  window.scrollTo(x, y);
}

/** Notifies on system color-scheme changes; returns the unsubscribe function. */
export function subscribeSystemTheme(onChange: () => void) {
  const query = window.matchMedia(DARK_SCHEME_QUERY);
  const handle = () => {
    restyleThemeColors();
    onChange();
  };
  query.addEventListener("change", handle);
  return () => query.removeEventListener("change", handle);
}

/**
 * Pins the page to a choice. `null` removes the pin so CSS follows the system.
 * Colors themselves live in themes.styles.css (`light-dark()`).
 */
export function applyThemeChoice(choice: Theme | null) {
  if (!isBrowser()) return;
  const root = document.documentElement;
  if (choice) root.dataset.theme = choice;
  else delete root.dataset.theme;
  restyleThemeColors();
}

/** Theme on screen: the manual choice, or the system when there is none. */
export function pageTheme(): Theme {
  const choice = document.documentElement.dataset.theme;
  return choice === "light" || choice === "dark" ? choice : systemTheme();
}

/** Notifies when the manual choice or the system scheme changes. */
export function subscribePageTheme(onChange: () => void) {
  const stopSystem = subscribeSystemTheme(onChange);
  const observer = new MutationObserver(onChange);
  observer.observe(document.documentElement, {
    attributes: true,
    attributeFilter: ["data-theme"],
  });
  return () => {
    stopSystem();
    observer.disconnect();
  };
}

export function nextTheme(theme: Theme): Theme {
  return theme === "dark" ? "light" : "dark";
}
