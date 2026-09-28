/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `MandalaFrame.hook.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the `MandalaFrame.hook.ts` module.

@created: 2026-09-28 10:20
@modified: 2026-09-28 10:20

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

"use client";

import { useEffect, useRef } from "react";
import type { Theme } from "@semantyk/ux/lib/theme";
import { V2_SRC } from "@/ux/lib/showcase-version";

type MandalaWindow = Window & {
  mandalaApplyChrome?: (theme: Theme, shellBordersOn: boolean) => void;
};

export function useMandalaFrame(theme: Theme, shellBorders: boolean) {
  const ref = useRef<HTMLIFrameElement>(null);

  useEffect(() => {
    const iframe = ref.current;
    if (!iframe) return;

    let ro: ResizeObserver | undefined;

    const syncHeight = () => {
      const doc = iframe.contentDocument;
      if (!doc?.documentElement) return;
      iframe.style.height = `${doc.documentElement.scrollHeight}px`;
    };

    const apply = () => {
      const win = iframe.contentWindow as MandalaWindow | null;
      win?.mandalaApplyChrome?.(theme, shellBorders);
      syncHeight();

      const doc = iframe.contentDocument;
      if (!doc?.documentElement || ro) return;
      ro = new ResizeObserver(syncHeight);
      ro.observe(doc.documentElement);
      ro.observe(doc.body);
    };

    apply();
    iframe.addEventListener("load", apply);
    return () => {
      iframe.removeEventListener("load", apply);
      ro?.disconnect();
    };
  }, [theme, shellBorders]);

  return { ref, src: V2_SRC };
}
