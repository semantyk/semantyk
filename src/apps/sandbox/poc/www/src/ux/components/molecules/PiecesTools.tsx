import { useRouter } from "next/navigation";
import { ButtonGroup } from "@semantyk/ux/components/molecules/ButtonGroup/ButtonGroup";
import { DEFAULT_VERSION, VERSIONS, versionPath } from "@/ux/lib/showcase-version";

/** Controles propios de Identidad. */
export function PiecesTools() {
  const router = useRouter();

  return (
    <ButtonGroup
      collapsed
      orientation="vertical"
      aria-label="Versión"
      options={VERSIONS}
      value={DEFAULT_VERSION}
      onValueChange={(version) => router.push(versionPath(version))}
    />
  );
}
