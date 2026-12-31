import { useLayoutEffect, useSyncExternalStore } from "react";
import {
  applyThemeChoice,
  pageTheme,
  pageThemeChoice,
  subscribePageTheme,
  type Theme,
} from "@semantyk/ux/lib/theme";
import { readThemeOverride, writeThemeOverride } from "./theme-override";

/** `theme`: el que se ve. `choice`: el elegido, o `null` si sigue al sistema. */
export function useTheme() {
  const theme = useSyncExternalStore(subscribePageTheme, pageTheme, (): Theme => "light");
  const choice = useSyncExternalStore(subscribePageTheme, pageThemeChoice, () => null);

  const setChoice = (next: Theme | null) => {
    writeThemeOverride(next);
    applyThemeChoice(next);
  };

  return { theme, choice, setChoice };
}

/** Lo usa cada página: todas comparten el tema guardado. */
export function useSavedTheme() {
  useLayoutEffect(() => applyThemeChoice(readThemeOverride()), []);
}
