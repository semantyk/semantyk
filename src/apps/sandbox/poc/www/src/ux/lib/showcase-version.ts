/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `showcase-version.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the `showcase-version.ts` module.

@created: 2026-09-28 10:20
@modified: 2026-12-30 10:40

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

export type ShowcaseVersion = "0.2" | "0.3" | "0.4";

export const VERSIONS: readonly { value: ShowcaseVersion; label: string }[] = [
  { value: "0.4", label: "v0.4" },
  { value: "0.3", label: "v0.3" },
  { value: "0.2", label: "v0.2" },
];

export const DEFAULT_VERSION = "0.4" satisfies ShowcaseVersion;

export type PreviousVersion = Exclude<ShowcaseVersion, typeof DEFAULT_VERSION>;

/** Cada versión anterior tiene su dirección: su código se descarga solo al abrirla. */
export function versionPath(version: ShowcaseVersion) {
  return version === DEFAULT_VERSION ? "/identity" : `/identity/${version}`;
}

export function isShowcaseVersion(value: unknown): value is ShowcaseVersion {
  return VERSIONS.some((version) => version.value === value);
}

/** Mandala HTML served from `public/v2`. */
export const V2_SRC = "/v2/index.html";
