import { useState } from "react";
import { LEVELS } from "@semantyk/ux/types/scale";
import { PiecesExample } from "@/ux/components/molecules/PiecesExample";
import { PiecesOptions } from "@/ux/components/molecules/PiecesOptions";
import "./ColorsBlock.styles.css";

/** Un nivel de la escala, de blanco (0) a negro (100). */
function colorOf(level: number, title = `Gris ${level}%`, name = title) {
  const channel = Math.round(255 * (1 - level / 100)).toString(16).padStart(2, "0");
  return {
    title,
    name,
    color: `var(--neutral-${level})`,
    hex: `#${channel.repeat(3)}`,
    /** El color de letra que mejor se lee encima. */
    ink: level <= 52 ? "black" : "white",
  };
}

type Color = ReturnType<typeof colorOf>;

const NEUTRALS = [colorOf(0, "Blanco"), colorOf(100, "Negro")];
/** Lo que hay entre los dos. */
const GRAYS = LEVELS.slice(1, -1).map((level) => colorOf(level, undefined, `${level}%`));

const swatch = ({ color, hex }: Color) => (
  <>
    <span className="colors-block-swatch" style={{ background: color }} />
    <small className="colors-block-hex">{hex}</small>
  </>
);

export function ColorsBlock() {
  const [color, setColor] = useState(GRAYS[12]);
  const choice = { value: color, onChange: setColor, preview: swatch };

  return (
    <>
      <PiecesExample>
        <div className="colors-block-example" style={{ background: color.color, color: color.ink }}>
          <span>{color.title}</span>
          <small>{color.hex}</small>
        </div>
      </PiecesExample>
      <PiecesOptions title="Neutros" options={NEUTRALS} {...choice} />
      <PiecesOptions title="Grises" scale columns={8} options={GRAYS} {...choice} />
    </>
  );
}
