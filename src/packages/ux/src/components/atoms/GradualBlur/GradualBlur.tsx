import clsx from "clsx";
import type { CSSProperties } from "react";
import "./GradualBlur.styles.css";

export type GradualBlurProps = {
  /** Nivel de difuminación al que llega, de 0 a 100, de 4 en 4. */
  level: number;
  /** Opacidad a la que llega el color de la página encima, de 0 a 100. Aumenta igual que la difuminación. */
  tint?: number;
  /** Hacia dónde aumenta. En una orilla, hacia ella. */
  direction?: "to top" | "to right" | "to bottom" | "to left";
  /** CSS no tiene una difuminación que varíe: se apilan capas, y cada una cuesta al deslizar.
      Con 13 se ve continua hasta en el nivel 100; en algo chico bastan 5. */
  layers?: number;
  /** En la orilla de algo que se recorre: se desvanece al llegar a su inicio o a su final, y si cabe completo no aparece.
      Quien la usa da su alto en `--edge-size`, y es quien la contiene o la fija. */
  edge?: "start" | "end";
  className?: string;
};

/** Lo mismo para lo que no es React: su clase, sus variables y las de cada capa. */
export function gradualBlur({
  level,
  tint = 0,
  edge,
  direction = edge === "start" ? "to top" : "to bottom",
  layers = 13,
  className,
}: GradualBlurProps) {
  return {
    className: clsx("gradual-blur", edge && `gradual-blur--${edge}`, className),
    style: {
      "--blur": `var(--blur-${level})`,
      "--tint": `${tint}%`,
      "--layers": layers,
      "--direction": direction,
    },
    layers: Array.from({ length: layers }, (_, index) => ({ "--layer": index + 1 })),
  };
}

/** Difumina lo que tiene detrás de nada hasta `level`, poco a poco. Su tamaño lo da quien la usa. */
export function GradualBlur(props: GradualBlurProps) {
  const { className, style, layers } = gradualBlur(props);
  return (
    <div aria-hidden className={className} style={style as CSSProperties}>
      {layers.map((layer, index) => <span key={index} style={layer as CSSProperties} />)}
    </div>
  );
}
