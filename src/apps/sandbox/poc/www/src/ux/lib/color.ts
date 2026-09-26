let pixel: CanvasRenderingContext2D | null = null;

function pixelContext() {
  if (!pixel) {
    const canvas = document.createElement("canvas");
    canvas.width = canvas.height = 1;
    pixel = canvas.getContext("2d", { colorSpace: "srgb", willReadFrequently: true });
  }
  return pixel;
}

/** `rrggbb` (sRGB) for any CSS color expression, e.g. `var(--moss-light)` or `color-mix(…)`. */
export function cssHex(value: string): string {
  const probe = document.createElement("span");
  probe.style.color = value;
  document.body.appendChild(probe);
  const resolved = getComputedStyle(probe).color;
  probe.remove();

  const context = pixelContext();
  if (!context) return "000000";
  context.clearRect(0, 0, 1, 1);
  context.fillStyle = "#000000";
  context.fillStyle = resolved;
  context.fillRect(0, 0, 1, 1);
  const [red, green, blue] = context.getImageData(0, 0, 1, 1).data;
  return [red, green, blue].map((channel) => channel.toString(16).padStart(2, "0")).join("");
}
