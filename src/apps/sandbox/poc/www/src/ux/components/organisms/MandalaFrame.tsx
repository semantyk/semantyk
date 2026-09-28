"use client";

import type { Theme } from "@semantyk/ux/lib/theme";
import { useMandalaFrame } from "./MandalaFrame.hook";

export type MandalaFrameProps = {
  theme: Theme;
  shellBorders: boolean;
};

export function MandalaFrame({ theme, shellBorders }: MandalaFrameProps) {
  const { ref, src } = useMandalaFrame(theme, shellBorders);

  return <iframe ref={ref} className="mandala-frame" src={src} title="Mandala design system v0.2" />;
}
