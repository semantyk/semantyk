"use client";

import {
  VERSIONS,
  isShowcaseVersion,
  type ShowcaseVersion,
} from "@/ux/lib/showcase-version";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/ux/previous/components/atoms/Select";

export type VersionSelectProps = {
  value: ShowcaseVersion;
  onChange: (version: ShowcaseVersion) => void;
};

export function VersionSelect({ value, onChange }: VersionSelectProps) {
  return (
    <Select
      value={value}
      items={VERSIONS}
      onValueChange={(next) => {
        if (isShowcaseVersion(next)) onChange(next);
      }}
    >
      <SelectTrigger className="tool" aria-label="Versión">
        <SelectValue />
      </SelectTrigger>
      <SelectContent className="tool-menu">
        {VERSIONS.map((version) => (
          <SelectItem key={version.value} value={version.value}>
            {version.label}
          </SelectItem>
        ))}
      </SelectContent>
    </Select>
  );
}
