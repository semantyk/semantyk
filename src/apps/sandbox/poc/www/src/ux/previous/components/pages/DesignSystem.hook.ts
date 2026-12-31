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

import { useRouter } from "next/navigation";
import { useEffect, useLayoutEffect, useState } from "react";
import { nextTheme, systemTheme } from "@semantyk/ux/lib/theme";
import type { HeaderToolsProps } from "@/ux/previous/components/molecules/HeaderTools";
import { trackAdaptiveRadius } from "@/ux/previous/lib/adaptive-radius";
import { applyShellBorders, readShellBorders } from "@/ux/previous/lib/shell-borders";
import { useSavedTheme, useTheme } from "@/ux/lib/use-theme";
import { versionPath, type PreviousVersion } from "@/ux/lib/showcase-version";

export function useDesignSystem(version: PreviousVersion): HeaderToolsProps {
  const router = useRouter();
  useSavedTheme();
  const { theme, setChoice } = useTheme();
  const [shellBorders, setShellBorders] = useState(true);

  useLayoutEffect(() => {
    const borders = readShellBorders();
    setShellBorders(borders);
    applyShellBorders(borders);
  }, []);

  useEffect(() => {
    if (version === "0.3") return trackAdaptiveRadius();
  }, [version]);

  return {
    version,
    onVersionChange: (next) => router.push(versionPath(next)),
    theme,
    onToggleTheme: () => {
      const next = nextTheme(theme);
      setChoice(next === systemTheme() ? null : next);
    },
    shellBorders,
    onToggleShellBorders: () =>
      setShellBorders((on) => {
        const next = !on;
        applyShellBorders(next);
        return next;
      }),
  };
}
