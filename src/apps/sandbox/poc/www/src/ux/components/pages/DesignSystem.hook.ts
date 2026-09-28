/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `DesignSystem.hook.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the `DesignSystem.hook.ts` module.

@created: 2026-09-28 10:20
@modified: 2026-09-28 10:20

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

"use client";

import { useEffect, useState, useSyncExternalStore } from "react";
import {
  nextTheme,
  subscribeSystemTheme,
  systemTheme,
  type Theme,
} from "@semantyk/ux/lib/theme";
import { paintTheme } from "./DesignSystem.logic";
import type { HeaderToolsProps } from "@/ux/components/molecules/HeaderTools";
import { trackAdaptiveRadius } from "@/ux/lib/adaptive-radius";
import { applyShellBorders, readShellBorders } from "@/ux/lib/shell-borders";
import {
  DEFAULT_VERSION,
  type ShowcaseVersion,
} from "@/ux/lib/showcase-version";

function getServerThemeSnapshot(): Theme {
  return "light";
}

export function useDesignSystem(): HeaderToolsProps {
  const system = useSyncExternalStore(
    subscribeSystemTheme,
    systemTheme,
    getServerThemeSnapshot,
  );
  const [override, setOverride] = useState<Theme | null>(null);
  const theme = override ?? system;
  const [version, setVersion] = useState<ShowcaseVersion>(DEFAULT_VERSION);
  const [shellBorders, setShellBorders] = useState(true);
  // Gates the DOM writers below until the stored/OS state has been read after hydration.
  const [ready, setReady] = useState(false);

  useEffect(() => {
    setShellBorders(readShellBorders());
    setReady(true);
  }, []);

  useEffect(() => {
    if (ready) paintTheme(theme);
  }, [theme, ready]);

  useEffect(() => {
    if (ready) applyShellBorders(shellBorders);
  }, [shellBorders, ready]);

  useEffect(() => {
    if (ready && version === "0.3") return trackAdaptiveRadius();
  }, [version, ready]);

  return {
    version,
    onVersionChange: setVersion,
    theme,
    onToggleTheme: () =>
      setOverride((current) => {
        const next = nextTheme(current ?? system);
        return next === system ? null : next;
      }),
    shellBorders,
    onToggleShellBorders: () => setShellBorders((on) => !on),
  };
}
