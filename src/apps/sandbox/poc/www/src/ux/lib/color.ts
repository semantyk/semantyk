/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `color.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the `color.ts` module.

@created: 2026-09-28 10:20
@modified: 2026-09-28 10:20

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

let pixel: CanvasRenderingContext2D | null = null;

function pixelContext() {
  if (!pixel) {
    const canvas = document.createElement("canvas");
    canvas.width = canvas.height = 1;
    pixel = canvas.getContext("2d", { colorSpace: "srgb", willReadFrequently: true });
  }
  return pixel;
}

function channels(value: string): [number, number, number] {
  const probe = document.createElement("span");
  probe.style.color = value;
  document.body.appendChild(probe);
  const resolved = getComputedStyle(probe).color;
  probe.remove();

  const match = resolved.match(/^rgba?\(\s*([\d.]+)[,\s]+([\d.]+)[,\s]+([\d.]+)/);
  if (match) {
    return [1, 2, 3].map((index) => Math.round(Number(match[index]))) as [number, number, number];
  }

  const context = pixelContext();
  if (!context) return [0, 0, 0];
  context.clearRect(0, 0, 1, 1);
  context.fillStyle = "#000000";
  context.fillStyle = resolved;
  context.fillRect(0, 0, 1, 1);
  const [red, green, blue] = context.getImageData(0, 0, 1, 1).data;
  return [red, green, blue];
}

/** `rrggbb` (sRGB) for any CSS color expression, e.g. `var(--moss-light)` or `color-mix(…)`. */
export function cssHex(value: string): string {
  return channels(value)
    .map((channel) => channel.toString(16).padStart(2, "0"))
    .join("");
}

function luminance([red, green, blue]: [number, number, number]): number {
  const linear = (channel: number) => {
    const s = channel / 255;
    return s <= 0.04045 ? s / 12.92 : ((s + 0.055) / 1.055) ** 2.4;
  };
  return 0.2126 * linear(red) + 0.7152 * linear(green) + 0.0722 * linear(blue);
}

/** WCAG contrast of two CSS colors. 1 means they are the same. */
export function contrastRatio(color: string, against: string): number {
  const [left, right] = [luminance(channels(color)), luminance(channels(against))];
  const [hi, lo] = left > right ? [left, right] : [right, left];
  return (hi + 0.05) / (lo + 0.05);
}
