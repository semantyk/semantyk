import { useState, type ReactNode } from "react";
import { PiecesExample } from "./PiecesExample";

/** Ejemplo con una casilla para habilitarlo o deshabilitarlo. */
export function PiecesToggleExample({ children }: { children: (disabled: boolean) => ReactNode }) {
  const [enabled, setEnabled] = useState(true);
  return (
    <PiecesExample>
      {children(!enabled)}
      <input
        type="checkbox"
        title="Habilitado"
        checked={enabled}
        onChange={({ target }) => setEnabled(target.checked)}
      />
    </PiecesExample>
  );
}
