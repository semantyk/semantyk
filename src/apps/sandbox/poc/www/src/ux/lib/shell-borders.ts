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
