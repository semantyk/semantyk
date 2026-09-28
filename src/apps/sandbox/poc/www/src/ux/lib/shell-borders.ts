/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `shell-borders.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the `shell-borders.ts` module.

@created: 2026-09-28 10:20
@modified: 2026-09-28 10:20

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

export const SHELL_BORDERS_KEY = "semantyk-shell-borders";

export function readShellBorders(): boolean {
  try {
    return sessionStorage.getItem(SHELL_BORDERS_KEY) !== "off";
  } catch {
    return true;
  }
}

export function applyShellBorders(on: boolean) {
  const root = document.documentElement;
  if (on) delete root.dataset.shellBorders;
  else root.dataset.shellBorders = "off";
  try {
    sessionStorage.setItem(SHELL_BORDERS_KEY, on ? "on" : "off");
  } catch {
    /* sessionStorage unavailable (private mode): state lives in memory only. */
  }
}
