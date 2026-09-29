/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `theme-override.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file stores a manual theme choice. Absent, the page follows the system.

@created: 2026-09-29 10:00
@modified: 2026-09-29 10:00

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

import type { Theme } from "@semantyk/ux/lib/theme";

export const THEME_KEY = "semantyk-theme";

export function readThemeOverride(): Theme | null {
  try {
    const value = localStorage.getItem(THEME_KEY);
    return value === "light" || value === "dark" ? value : null;
  } catch {
    return null;
  }
}

export function writeThemeOverride(theme: Theme | null) {
  try {
    if (theme) localStorage.setItem(THEME_KEY, theme);
    else localStorage.removeItem(THEME_KEY);
  } catch {
    /* localStorage unavailable (private mode): the choice lives in memory only. */
  }
}
