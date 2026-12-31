import { useState } from "react";
import { IconHandClick } from "@tabler/icons-react";
import { Button, type ButtonProps } from "@semantyk/ux/components/atoms/Button/Button";
import { SIZES } from "@semantyk/ux/types/scale";
import { PiecesSection } from "@/ux/components/molecules/PiecesSection";
import { PiecesSample, PiecesSamples, STATES } from "@/ux/components/molecules/PiecesSamples";
import { PiecesToggleExample } from "@/ux/components/molecules/PiecesToggleExample";
import { PiecesTypes, contentOf, usePiecesType } from "@/ux/components/molecules/PiecesTypes";

const VARIANTS = [
  { title: "Con fondo", variant: "filled" },
  { title: "Sin fondo", variant: "ghost" },
] as const;

const SIZE_SAMPLES = Object.fromEntries(SIZES.map((size) => [size.toUpperCase(), { size }]));

export function ButtonBlock() {
  const [type, setType] = usePiecesType();
  const [selected, setSelected] = useState(false);
  const content = contentOf(type, IconHandClick, "Botón");

  const samples = (buttons: Record<string, ButtonProps>, variant?: ButtonProps["variant"]) => (
    <PiecesSamples>
      {Object.entries(buttons).map(([name, button]) => (
        <PiecesSample key={name} name={name}>
          <Button {...content} {...button} variant={variant} />
        </PiecesSample>
      ))}
    </PiecesSamples>
  );

  return (
    <>
      <PiecesToggleExample>
        {(disabled) => (
          <Button
            {...content}
            aria-pressed={selected}
            disabled={disabled}
            onClick={() => setSelected(!selected)}
          />
        )}
      </PiecesToggleExample>
      <PiecesTypes value={type} onChange={setType} icon={IconHandClick} label="Botón" />
      <PiecesSection title="Estados" level={5}>
        {VARIANTS.map(({ title, variant }) => (
          <PiecesSection key={variant} title={title} level={6}>
            {samples(STATES, variant)}
          </PiecesSection>
        ))}
      </PiecesSection>
      <PiecesSection title="Tamaños" level={5}>
        {samples(SIZE_SAMPLES)}
      </PiecesSection>
    </>
  );
}
