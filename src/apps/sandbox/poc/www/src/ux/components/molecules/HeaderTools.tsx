import { ShellBordersToggle } from "@/ux/components/molecules/ShellBordersToggle";
import { ThemeToggle } from "@/ux/components/molecules/ThemeToggle";
import { VersionSelect } from "@/ux/components/molecules/VersionSelect";
import type { ShowcaseVersion } from "@/ux/lib/showcase-version";
import type { Theme } from "@semantyk/ux/lib/theme";

export type HeaderToolsProps = {
  version: ShowcaseVersion;
  onVersionChange: (version: ShowcaseVersion) => void;
  theme: Theme;
  onToggleTheme: () => void;
  shellBorders: boolean;
  onToggleShellBorders: () => void;
};

export function HeaderTools({
  version,
  onVersionChange,
  theme,
  onToggleTheme,
  shellBorders,
  onToggleShellBorders,
}: HeaderToolsProps) {
  return (
    <div className="page-header-tools">
      <VersionSelect value={version} onChange={onVersionChange} />
      <ThemeToggle theme={theme} onToggle={onToggleTheme} />
      <ShellBordersToggle on={shellBorders} onToggle={onToggleShellBorders} />
    </div>
  );
}
