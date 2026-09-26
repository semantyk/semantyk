"use client";

import { useEffect, useRef } from "react";
import type { Theme } from "@semantyk/ux/lib/theme";
import { V2_SRC } from "@/ux/lib/showcase-version";

export type MandalaFrameProps = {
  theme: Theme;
  shellBorders: boolean;
};

type MandalaWindow = Window & {
  mandalaApplyChrome?: (theme: Theme, shellBordersOn: boolean) => void;
};

export function MandalaFrame({ theme, shellBorders }: MandalaFrameProps) {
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

  return (
    <iframe
      ref={ref}
      className="mandala-frame"
      src={V2_SRC}
      title="Mandala design system v0.2"
    />
  );
}
