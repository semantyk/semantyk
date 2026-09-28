import type { ReactNode } from "react";
import { TypeSample, type TypeStep } from "@/ux/components/atoms/TypeSample";

export type TypeWeight = { label: string; className: string };

export type TypeCardProps = {
  font: string;
  name: string;
  weights: readonly TypeWeight[];
  columns: readonly (readonly TypeStep[])[];
  /** Rendered as the first steps column (e.g. a code sample). */
  sample?: ReactNode;
};

export function TypeCard({ font, name, weights, columns, sample }: TypeCardProps) {
  return (
    <article className={`type-card ${font}`}>
      <div className="type-grid">
        <p className="type-name">{name}</p>
        <ul className="type-weights">
          {weights.map((weight) => (
            <li key={weight.label} className={weight.className}>
              {weight.label}
            </li>
          ))}
        </ul>
        <div className="type-steps">
          {sample}
          {columns.map((column) => (
            <div key={column[0].tag} className="type-col">
              {column.map((step) => (
                <TypeSample key={step.tag} {...step} />
              ))}
            </div>
          ))}
        </div>
      </div>
    </article>
  );
}
