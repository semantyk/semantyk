import clsx from "clsx";
import type { CSSProperties, ReactNode } from "react";
import { PiecesBadge } from "@/ux/components/atoms/PiecesBadge";
import { PiecesSection, type Level } from "./PiecesSection";
import "./PiecesOptions.styles.css";

type PiecesOptionsProps<Option> = {
  title: string;
  /** Si es una pieza del sidebar, su `id`. */
  id?: string;
  level?: Level;
  options: readonly Option[];
  /** Los niveles de una escala: más chicos y juntos. */
  scale?: boolean;
  /** Cuántas opciones van por fila en compu; de los niveles, en tableta, la mitad. */
  columns?: number;
  value: Option;
  onChange: (option: Option) => void;
  preview: (option: Option) => ReactNode;
};

/** Sección para elegir qué enseñan las muestras de una pieza. Por ahora botones: la pieza Tab Bar los reemplaza. */
export function PiecesOptions<Option extends { name: string }>({
  title,
  id,
  level = 5,
  options,
  scale,
  columns = scale ? 13 : 3,
  value,
  onChange,
  preview,
}: PiecesOptionsProps<Option>) {
  return (
    <PiecesSection id={id} title={title} level={level}>
      <div
        className={clsx("pieces-options", scale && "pieces-options--scale")}
        style={{ "--columns": columns } as CSSProperties}
        role="group"
        aria-label={title}
      >
        {options.map((option) => (
          <button
            key={option.name}
            type="button"
            className="interactive interactive--ghost"
            aria-pressed={option === value}
            onClick={() => onChange(option)}
          >
            {preview(option)}
            <PiecesBadge>{option.name}</PiecesBadge>
          </button>
        ))}
      </div>
    </PiecesSection>
  );
}
