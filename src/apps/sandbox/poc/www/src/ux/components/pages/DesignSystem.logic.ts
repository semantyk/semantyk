/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `DesignSystem.logic.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the `DesignSystem.logic.ts` module.

@created: 2026-09-28 10:20
@modified: 2026-09-28 10:20

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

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
