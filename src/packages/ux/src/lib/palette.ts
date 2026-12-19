/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `palette.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the `palette.ts` module.

@created: 2026-09-28 10:20
@modified: 2026-09-28 10:20

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

/** Must mirror the --{name}-light/-dark and --gray-N primitives in styles/css/colors.styles.css. */
export const NEUTRALS = [
  "paper",
  "parchment",
  "sand",
  "linen",
  "stone",
  "driftwood",
  "walnut",
  "charcoal",
  "ink",
  "obsidian",
] as const;

export const HUES = [
  "wine",
  "crimson",
  "terracotta",
  "rust",
  "clay",
  "apricot",
  "ochre",
  "amber",
  "marigold",
  "olive",
  "sage",
  "moss",
  "fern",
  "cedar",
  "celadon",
  "denim",
  "indigo",
  "mauve",
  "plum",
  "rose",
] as const;

export const GRAY_COUNT = 20;
