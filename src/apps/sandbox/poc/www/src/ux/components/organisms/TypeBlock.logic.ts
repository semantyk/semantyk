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

import type { TypeStep } from "@/ux/components/atoms/TypeSample";
import type { TypeWeight } from "@/ux/components/molecules/TypeCard";

function numberedSteps(prefix: string, name: string, styles: string[]): TypeStep[] {
  return styles.map((className, index) => ({
    tag: `${prefix}${index + 1}`,
    sample: `${name} ${index + 1}`,
    className,
  }));
}

const SCALE: TypeStep[] = [
  { tag: "XL", sample: "Extra grande", className: "text-xl" },
  { tag: "LG", sample: "Grande", className: "text-lg" },
  { tag: "MD", sample: "Mediano", className: "text-base" },
  { tag: "SM", sample: "Pequeño", className: "text-sm" },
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
    columns: [
      numberedSteps("D", "Título", [
        "text-4xl font-bold",
        "text-3xl font-semibold",
        "text-2xl font-medium",
        "text-xl font-normal",
        "text-lg font-medium",
      ]),
      quietFrom("MD"),
    ],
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
    columns: [
      numberedSteps("H", "Encabezado", [
        "text-2xl font-bold",
        "text-xl font-bold",
        "text-lg font-semibold",
        "text-base font-semibold",
        "text-sm font-medium",
      ]),
      quietFrom("MD"),
    ],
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
    columns: [quietFrom("SM")],
    code: true,
  },
];
