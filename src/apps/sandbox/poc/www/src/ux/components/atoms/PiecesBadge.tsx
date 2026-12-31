import "./PiecesBadge.styles.css";

/** Nombre corto bajo una muestra. */
export function PiecesBadge({ children }: { children: string }) {
  return <small className="pieces-badge">{children}</small>;
}
