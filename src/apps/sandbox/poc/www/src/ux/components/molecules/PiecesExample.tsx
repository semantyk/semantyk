import type { ReactNode } from "react";
import "./PiecesExample.styles.css";

/** Ejemplo interactivo con el que abre cada pieza. */
export function PiecesExample({ children }: { children: ReactNode }) {
  return <div className="pieces-example">{children}</div>;
}
