/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `scale.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the size names for the Semantyk design system.

@created: 2026-12-30 10:16
@modified: 2026-12-30 10:59

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

/** Tamaños de la UX, de chico a grande. Sus medidas están en `scale.styles.css`. */
export const SIZES = ["xs", "sm", "md", "lg", "xl", "2xl"] as const;

export type Size = (typeof SIZES)[number];

/** De nada (0) a todo (100), de 4 en 4: los usan los grises, la difuminación y la sombra. */
export const LEVELS = Array.from({ length: 26 }, (_, index) => index * 4);
