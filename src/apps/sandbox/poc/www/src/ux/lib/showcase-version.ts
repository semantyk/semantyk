export type ShowcaseVersion = "0.2" | "0.3";

export const VERSIONS: readonly { value: ShowcaseVersion; label: string }[] = [
  { value: "0.3", label: "v0.3" },
  { value: "0.2", label: "v0.2" },
];

export const DEFAULT_VERSION: ShowcaseVersion = "0.3";

export function isShowcaseVersion(value: unknown): value is ShowcaseVersion {
  return VERSIONS.some((version) => version.value === value);
}

/** Mandala HTML served from `public/v2`. */
export const V2_SRC = "/v2/index.html";
