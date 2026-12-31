import { useState } from "react";
import { Slider } from "@semantyk/ux/components/atoms/Slider/Slider";
import { SIZES } from "@semantyk/ux/types/scale";
import { PiecesOptions } from "@/ux/components/molecules/PiecesOptions";
import { PiecesSample, PiecesSamples, STATES } from "@/ux/components/molecules/PiecesSamples";
import { PiecesSection } from "@/ux/components/molecules/PiecesSection";
import { PiecesToggleExample } from "@/ux/components/molecules/PiecesToggleExample";
import "./SliderBlock.styles.css";

const ORIENTATIONS = [
  { name: "Horizontal", orientation: "horizontal" },
  { name: "Vertical", orientation: "vertical" },
] as const;

/** Un deslizador no tiene Seleccionado; al llegar con el teclado, el contorno va en su botón. */
const { Disabled, Default, Hover, Presionado } = STATES;
const SAMPLE = { "aria-label": "Muestra", value: 50 };

export function SliderBlock() {
  const [direction, setDirection] = useState<(typeof ORIENTATIONS)[number]>(ORIENTATIONS[0]);
  const [value, setValue] = useState(50);
  const { orientation } = direction;

  return (
    <>
      <PiecesToggleExample>
        {(disabled) => (
          <Slider aria-label="Ejemplo" orientation={orientation} value={value} onValueChange={setValue} disabled={disabled} />
        )}
      </PiecesToggleExample>
      <PiecesOptions
        title="Orientación"
        columns={2}
        options={ORIENTATIONS}
        value={direction}
        onChange={setDirection}
        /* Solo la apariencia: un botón no puede llevar un control adentro. */
        preview={({ orientation }) => (
          <span className="slider-block-preview" data-orientation={orientation} />
        )}
      />
      <PiecesSection title="Estados" level={5}>
        <PiecesSamples>
          {Object.entries({ Disabled, Default, Hover, Presionado }).map(([name, state]) => (
            <PiecesSample key={name} name={name}>
              <div className="slider-block-sample">
                <Slider {...SAMPLE} {...state} orientation={orientation} />
              </div>
            </PiecesSample>
          ))}
        </PiecesSamples>
      </PiecesSection>
      <PiecesSection title="Tamaños" level={5}>
        <PiecesSamples>
          {SIZES.map((size) => (
            <PiecesSample key={size} name={size.toUpperCase()}>
              <div className="slider-block-sample">
                <Slider {...SAMPLE} size={size} orientation={orientation} />
              </div>
            </PiecesSample>
          ))}
        </PiecesSamples>
      </PiecesSection>
    </>
  );
}
