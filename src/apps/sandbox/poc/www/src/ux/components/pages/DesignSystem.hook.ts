/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `DesignSystem.hook.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the `DesignSystem.hook.ts` module.

@created: 2026-09-28 10:20
@modified: 2026-09-29 10:10

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

"use client";

import { useEffect, useLayoutEffect, useState, useSyncExternalStore } from "react";
import {
  applyThemeChoice,
  nextTheme,
  subscribeSystemTheme,
  systemTheme,
  type Theme,
} from "@semantyk/ux/lib/theme";
import type { HeaderToolsProps } from "@/ux/components/molecules/HeaderTools";
import { trackAdaptiveRadius } from "@/ux/lib/adaptive-radius";
import { applyShellBorders, readShellBorders } from "@/ux/lib/shell-borders";
import { readThemeOverride, writeThemeOverride } from "@/ux/lib/theme-override";
import {
  DEFAULT_VERSION,
  type ShowcaseVersion,
} from "@/ux/lib/showcase-version";

export function useDesignSystem(): HeaderToolsProps {
  const system = useSyncExternalStore(subscribeSystemTheme, systemTheme, (): Theme => "light");
  const [override, setOverride] = useState<Theme | null>(null);
  const theme = override ?? system;
  const [version, setVersion] = useState<ShowcaseVersion>(DEFAULT_VERSION);
  const [shellBorders, setShellBorders] = useState(true);

  useLayoutEffect(() => {
    const choice = readThemeOverride();
    const borders = readShellBorders();
    setOverride(choice);
    setShellBorders(borders);
    applyThemeChoice(choice);
    applyShellBorders(borders);
  }, []);

  useEffect(() => {
    if (version === "0.3") return trackAdaptiveRadius();
  }, [version]);

  return {
    version,
    onVersionChange: setVersion,
    theme,
    onToggleTheme: () =>
      setOverride((current) => {
        const chosen = nextTheme(current ?? system);
        const next = chosen === system ? null : chosen;
        writeThemeOverride(next);
        applyThemeChoice(next);
        return next;
      }),
    shellBorders,
    onToggleShellBorders: () =>
      setShellBorders((on) => {
        const next = !on;
        applyShellBorders(next);
        return next;
      }),
  };
}
