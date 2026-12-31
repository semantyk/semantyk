/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `TypeBlock.logic.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the `TypeBlock.logic.ts` module.

@created: 2026-09-28 10:20
@modified: 2026-09-28 10:20

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

import type { TypeStep } from "@/ux/previous/components/atoms/TypeSample";
import type { TypeWeight } from "@/ux/previous/components/molecules/TypeCard";

function numberedSteps(prefix: string, name: string, styles: string[]): TypeStep[] {
  return styles.map((className, index) => ({
    tag: `${prefix}${index + 1}`,
    sample: `${name} ${index + 1}`,
    className,
  }));
}

const SCALE: TypeStep[] = [
  { tag: "2XL", sample: "Doble extra", className: "text-2xl" },
  { tag: "XL", sample: "Extra grande", className: "text-xl" },
  { tag: "L", sample: "Grande", className: "text-l" },
  { tag: "MD", sample: "Mediano", className: "text-md" },
  { tag: "S", sample: "Pequeño", className: "text-s" },
  { tag: "XS", sample: "Extra pequeño", className: "text-xs" },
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

const DISPLAYS = numberedSteps("D", "Título", [
  "type-display text-5xl font-bold md:text-7xl xl:text-9xl",
  "type-display text-4xl font-semibold md:text-6xl xl:text-8xl",
  "type-display text-3xl font-medium md:text-5xl xl:text-7xl",
  "type-display text-2xl font-normal md:text-4xl xl:text-6xl",
  "type-display text-xl font-medium md:text-3xl xl:text-5xl",
]);

const HEADINGS = numberedSteps("H", "Encabezado", [
  "text-2xl font-bold md:text-3xl xl:text-4xl",
  "text-xl font-bold md:text-2xl xl:text-3xl",
  "text-l font-semibold md:text-xl xl:text-2xl",
  "text-md font-semibold md:text-l xl:text-xl",
  "text-s font-medium md:text-md xl:text-l",
]);

const BODY = quietFrom("MD");

export type TypeFamily = {
  title: string;
  font: string;
  name: string;
  weights: TypeWeight[];
  columns: TypeStep[][];
  code?: boolean;
};

export const FAMILIES: TypeFamily[] = [
  {
    title: "Serif",
    font: "font-serif",
    name: "Libre Baskerville",
    weights: withItalics(TEXT_WEIGHTS),
    columns: [DISPLAYS, HEADINGS, BODY],
  },
  {
    title: "Sans",
    font: "font-sans",
    name: "Plus Jakarta Sans",
    weights: withItalics([
      ["Extranegrita", "font-extrabold"],
      ...TEXT_WEIGHTS,
      ["Fina", "font-light"],
      ["Extrafina", "font-extralight"],
    ]),
    columns: [DISPLAYS, HEADINGS, BODY],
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
    columns: [DISPLAYS, HEADINGS, BODY],
    code: true,
  },
];
