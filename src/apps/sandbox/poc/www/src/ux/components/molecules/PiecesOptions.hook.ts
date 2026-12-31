import { useState } from "react";
import { LEVELS } from "@semantyk/ux/types/scale";

/** Los niveles de una escala, como opciones. */
export const LEVEL_OPTIONS = LEVELS.map((level) => ({ name: `${level}%`, level }));

export type LevelOption = (typeof LEVEL_OPTIONS)[number];

export const useLevel = (initial: number) => useState(() => LEVEL_OPTIONS.find(({ level }) => level === initial)!);
