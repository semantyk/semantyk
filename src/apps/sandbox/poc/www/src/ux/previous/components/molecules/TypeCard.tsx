"use client";

import type { ReactNode } from "react";
import { TypeSample, type TypeStep } from "@/ux/previous/components/atoms/TypeSample";
import { useTypeCardFit } from "./TypeCard.hook";

export type TypeWeight = { label: string; className: string };

export type TypeCardProps = {
  font: string;
  name: string;
  weights: readonly TypeWeight[];
  columns: readonly (readonly TypeStep[])[];
  /** Rendered under the sample grid (e.g. a code sample). */
  sample?: ReactNode;
};

function SampleBlock({ steps }: { steps: readonly TypeStep[] }) {
  return (
    <div className="type-block">
      {steps.map((step) => (
        <TypeSample key={step.tag} {...step} />
      ))}
    </div>
  );
}

export function TypeCard({ font, name, weights, columns, sample }: TypeCardProps) {
  const [displays = [], headings = [], body = []] = columns;
  const card = useTypeCardFit();

  return (
    <article ref={card} className={`type-card ${font}`}>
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
          <SampleBlock steps={displays} />
          <SampleBlock steps={headings} />
          <SampleBlock steps={body} />
          {sample}
        </div>
      </div>
    </article>
  );
}
