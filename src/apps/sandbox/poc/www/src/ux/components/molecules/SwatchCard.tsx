"use client";

import { useEffect, useState, type CSSProperties } from "react";
import { cssHex } from "@/ux/lib/color";

export type SwatchCardProps =
  | { kind: "named"; name: string }
  | { kind: "gray"; n: number };

export function SwatchCard(props: SwatchCardProps) {
  const named = props.kind === "named";
  const label = named ? props.name : `gray-${props.n}`;
  const light = named ? `--${props.name}-light` : `--gray-${props.n}`;
  const dark = named ? `--${props.name}-dark` : light;
  const [hexes, setHexes] = useState<string[]>([]);

  useEffect(() => {
    const tokens = named ? [light, dark] : [light];
    setHexes(tokens.map((token) => `#${cssHex(`var(${token})`)}`));
  }, [named, light, dark]);

  const style = { "--c-light": `var(${light})`, "--c-dark": `var(${dark})` } as CSSProperties;

  return (
    <article className={named ? "swatch-card" : "swatch-card swatch-card--gray"} style={style}>
      <div className="swatch" aria-hidden />
      <div className="swatch-meta">
        {named && <span className="swatch-chip swatch-chip--light" aria-hidden />}
        <span className="swatch-name">{label}</span>
        {named && <span className="swatch-chip swatch-chip--dark" aria-hidden />}
      </div>
      <div className="swatch-hexes">
        {hexes.map((hex, i) => (
          <span key={i}>{hex}</span>
        ))}
      </div>
    </article>
  );
}
