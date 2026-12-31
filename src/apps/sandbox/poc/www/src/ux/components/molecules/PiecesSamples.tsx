import type { CSSProperties, ReactNode } from "react";
import { PiecesBadge } from "@/ux/components/atoms/PiecesBadge";
import "./PiecesSamples.styles.css";

/** Fija un estado que solo ocurre al interactuar. */
const state = (name: string) =>
  ({ "--fill": `var(--fill-${name})`, "--content": `var(--content-${name})` }) as CSSProperties;

/** De suave a fuerte. Los comparten las piezas que se ven como un botón. */
export const STATES = {
  Disabled: { disabled: true },
  Default: {},
  Hover: { style: state("hover") },
  Seleccionado: { style: state("selected") },
  Presionado: { style: state("pressed") },
  Highlighted: { style: state("pressed"), className: "pieces-highlighted" },
};

/** Muestras repartidas a lo ancho. */
export function PiecesSamples({ children }: { children: ReactNode }) {
  return <ul className="pieces-samples">{children}</ul>;
}

/** Una muestra y su badge. Está fija: no responde ni se llega a ella con el teclado. */
export function PiecesSample({ name, children }: { name: string; children: ReactNode }) {
  return (
    <li>
      <div inert>{children}</div>
      <PiecesBadge>{name}</PiecesBadge>
    </li>
  );
}
