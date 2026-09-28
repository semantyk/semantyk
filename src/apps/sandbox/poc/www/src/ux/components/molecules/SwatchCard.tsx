"use client";

import { useEffect, useState, type CSSProperties } from "react";
import { contrastRatio, cssHex } from "@/ux/lib/color";

/** Below this, the fill disappears into the card and needs a hairline. */
const EDGE = 1.2;

export type SwatchCardProps =
  | { kind: "named"; name: string }
  | { kind: "gray"; n: number };

export function SwatchCard(props: SwatchCardProps) {
  const named = props.kind === "named";
  const label = named ? props.name : `gray-${props.n}`;
  const light = named ? `--${props.name}-light` : `--gray-${props.n}`;
  const dark = named ? `--${props.name}-dark` : light;
  const [hexes, setHexes] = useState<string[]>([]);
  const [edge, setEdge] = useState({ swatch: false, dark: false, light: false });

  useEffect(() => {
    const tokens = named ? [dark, light] : [light];
    const swatchColor = named ? `light-dark(var(${dark}), var(${light}))` : `var(${light})`;
    const faint = (color: string) => contrastRatio(color, "var(--card)") < EDGE;
    const read = () => {
      setHexes(tokens.map((token) => `#${cssHex(`var(${token})`)}`));
      setEdge({
        swatch: faint(swatchColor),
        dark: named ? faint(`var(${dark})`) : false,
        light: named ? faint(`var(${light})`) : false,
      });
    };
    read();
    const theme = new MutationObserver(read);
    theme.observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
    return () => theme.disconnect();
  }, [named, light, dark]);

  const style = {
    "--c-light": `var(${light})`,
    "--c-dark": `var(${dark})`,
  } as CSSProperties;

  return (
    <article className={named ? "swatch-card" : "swatch-card swatch-card--gray"} style={style}>
      <div className="swatch" data-edge={edge.swatch ? "" : undefined} aria-hidden />
      <div className="swatch-meta">
        {named && (
          <span className="swatch-chip swatch-chip--dark" data-edge={edge.dark ? "" : undefined} aria-hidden />
        )}
        <span className="swatch-name">{label}</span>
        {named && (
          <span className="swatch-chip swatch-chip--light" data-edge={edge.light ? "" : undefined} aria-hidden />
        )}
      </div>
      <div className="swatch-hexes">
        {hexes.map((hex, i) => (
          <span key={i}>{hex}</span>
        ))}
      </div>
    </article>
  );
}
