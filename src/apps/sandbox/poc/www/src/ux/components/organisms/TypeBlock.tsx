import { ShowcaseSection } from "@/ux/components/atoms/ShowcaseSection";
import { Subsection } from "@/ux/components/atoms/Subsection";
import type { TypeStep } from "@/ux/components/atoms/TypeSample";
import { CodeSample } from "@/ux/components/molecules/CodeSample";
import { TypeCard, type TypeWeight } from "@/ux/components/molecules/TypeCard";

function numberedSteps(prefix: string, name: string, styles: string[]): TypeStep[] {
  return styles.map((className, index) => ({
    tag: `${prefix}${index + 1}`,
    sample: `${name} ${index + 1}`,
    className,
  }));
}

const SCALE: TypeStep[] = [
  { tag: "XL", sample: "Extra grande", className: "text-body-xl" },
  { tag: "LG", sample: "Grande", className: "text-body-lg" },
  { tag: "MD", sample: "Mediano", className: "text-body-md" },
  { tag: "SM", sample: "Pequeño", className: "text-body-sm" },
  { tag: "XS", sample: "Extra pequeño", className: "text-body-xs" },
];

function quietFrom(tag: string): TypeStep[] {
  const start = SCALE.findIndex((step) => step.tag === tag);
  return SCALE.map((step, index) =>
    index >= start ? { ...step, className: `${step.className} type-quiet` } : step,
  );
}

function withItalics(pairs: [string, string][]): TypeWeight[] {
  return pairs.flatMap(([label, weight]) => [
    { label, className: weight },
    { label: `${label} Cursiva`, className: `${weight} italic` },
  ]);
}

const TEXT_WEIGHTS: [string, string][] = [
  ["Negrita", "font-bold"],
  ["Seminegrita", "font-semibold"],
  ["Mediana", "font-medium"],
  ["Regular", "font-normal"],
];

const DISPLAY = numberedSteps("D", "Título", [
  "text-display-1 font-bold",
  "text-display-2 font-semibold",
  "text-display-3 font-medium",
  "text-display-4 font-normal",
  "text-display-5 font-medium",
]);

const HEADINGS = numberedSteps("H", "Encabezado", [
  "text-heading-1 font-bold",
  "text-heading-2 font-bold",
  "text-heading-3 font-semibold",
  "text-heading-4 font-semibold",
  "text-heading-5 font-medium",
]);

const BODY = quietFrom("MD");
const MONO = quietFrom("SM");

const FAMILIES = [
  {
    title: "Serif",
    font: "font-serif",
    name: "Libre Baskerville",
    weights: withItalics(TEXT_WEIGHTS),
    columns: [DISPLAY, BODY],
  },
  {
    title: "Sans-serif",
    font: "font-sans",
    name: "Plus Jakarta Sans",
    weights: withItalics([
      ["Extranegrita", "font-extrabold"],
      ...TEXT_WEIGHTS,
      ["Fina", "font-light"],
      ["Extrafina", "font-extralight"],
    ]),
    columns: [HEADINGS, BODY],
  },
  {
    title: "Mono",
    font: "font-mono",
    name: "DM Mono",
    weights: withItalics([
      ["Mediana", "font-medium"],
      ["Regular", "font-normal"],
      ["Fina", "font-light"],
    ]),
    columns: [MONO],
    sample: <CodeSample />,
  },
];

export function TypeBlock() {
  return (
    <ShowcaseSection title="Tipografía">
      <div className="type-families">
        {FAMILIES.map(({ title, ...family }) => (
          <Subsection key={title} title={title}>
            <TypeCard {...family} />
          </Subsection>
        ))}
      </div>
    </ShowcaseSection>
  );
}
