"use client";

import { useEffect, useState, useSyncExternalStore } from "react";
import {
  applyTheme,
  nextTheme,
  subscribeSystemTheme,
  systemTheme,
  type Theme,
} from "@semantyk/ux/lib/theme";
import type { HeaderToolsProps } from "@/ux/components/molecules/HeaderTools";
import { trackAdaptiveRadius } from "@/ux/lib/adaptive-radius";
import { applyShellBorders, readShellBorders } from "@/ux/lib/shell-borders";
import {
  DEFAULT_VERSION,
  type ShowcaseVersion,
} from "@/ux/lib/showcase-version";

function paintTheme(theme: Theme) {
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
