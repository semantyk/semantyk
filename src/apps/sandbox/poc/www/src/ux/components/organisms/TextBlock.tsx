import { useState } from "react";
import { SIZES } from "@semantyk/ux/types/scale";
import { PiecesSection } from "@/ux/components/molecules/PiecesSection";
import { PiecesExample } from "@/ux/components/molecules/PiecesExample";
import { PiecesOptions } from "@/ux/components/molecules/PiecesOptions";
import { PiecesSample, PiecesSamples } from "@/ux/components/molecules/PiecesSamples";
import "./TextBlock.styles.css";

/** Pangrama: usa todas las letras del español. */
const PANGRAM =
  "Benjamín pidió una bebida de kiwi y fresa; Noé, sin vergüenza, la más exquisita champaña del menú.";

const WEIGHTS = {
  extralight: "Extrafina",
  light: "Fina",
  regular: "Regular",
  medium: "Mediana",
  semibold: "Seminegrita",
  bold: "Negrita",
  extrabold: "Extranegrita",
};

type Weight = keyof typeof WEIGHTS;

/** Cada familia trae solo algunos pesos. */
const FAMILIES: { name: string; font: string; weights: Weight[] }[] = [
  {
    name: "Serif",
    font: "Libre Baskerville",
    weights: ["regular", "medium", "semibold", "bold"],
  },
  {
    name: "Sans",
    font: "Plus Jakarta Sans",
    weights: ["extralight", "light", "regular", "medium", "semibold", "bold", "extrabold"],
  },
  { name: "Mono", font: "DM Mono", weights: ["light", "regular", "medium"] },
];

const fontFamily = (name: string) => `var(--font-${name.toLowerCase()})`;

/** Los seis de cada grupo. */
const STEPS = [1, 2, 3, 4, 5, 6];

type Group = {
  title: string;
  token: string;
  prefix?: string;
  weight: Weight;
  steps: readonly (string | number)[];
};

/** De grande a chico. */
const GROUPS: Group[] = [
  { title: "Títulos", token: "display", prefix: "D", weight: "medium", steps: STEPS },
  { title: "Encabezados", token: "heading", prefix: "H", weight: "medium", steps: STEPS },
  { title: "Cuerpo", token: "text", weight: "regular", steps: [...SIZES].reverse() },
];

type SampleProps = { name: string; family: string; weight: Weight; size: string };

function Sample({ name, family, weight, size }: SampleProps) {
  return (
    <PiecesSample name={name}>
      <span
        className="text-block-letters"
        style={{
          fontFamily: fontFamily(family),
          fontWeight: `var(--weight-${weight})`,
          fontSize: `var(--${size})`,
        }}
      >
        Aa
      </span>
    </PiecesSample>
  );
}

export function TextBlock() {
  const [family, setFamily] = useState(FAMILIES[1]);

  return (
    <>
      <PiecesExample>
        <div className="text-block-pangram">
          {FAMILIES.map((option) => (
            <p
              key={option.name}
              style={{ fontFamily: fontFamily(option.name) }}
              aria-hidden={option !== family}
            >
              {PANGRAM}
            </p>
          ))}
        </div>
      </PiecesExample>
      <PiecesOptions
        title="Tipografías"
        options={FAMILIES}
        value={family}
        onChange={setFamily}
        preview={({ name, font }) => <span style={{ fontFamily: fontFamily(name) }}>{font}</span>}
      />
      <PiecesSection title="Pesos" level={5}>
        <PiecesSamples>
          {family.weights.map((weight) => (
            <Sample
              key={weight}
              name={WEIGHTS[weight]}
              family={family.name}
              weight={weight}
              size="display-5"
            />
          ))}
        </PiecesSamples>
      </PiecesSection>
      <PiecesSection title="Tamaños" level={5}>
        {GROUPS.map(({ title, token, prefix = "", weight, steps }) => (
          <PiecesSection key={token} title={title} level={6}>
            <PiecesSamples>
              {steps.map((step) => (
                <Sample
                  key={step}
                  name={`${prefix}${step}`.toUpperCase()}
                  family={family.name}
                  weight={weight}
                  size={`${token}-${step}`}
                />
              ))}
            </PiecesSamples>
          </PiecesSection>
        ))}
      </PiecesSection>
    </>
  );
}
