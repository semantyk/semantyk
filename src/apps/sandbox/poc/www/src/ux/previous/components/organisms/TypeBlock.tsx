import { ShowcaseSection } from "@/ux/previous/components/atoms/ShowcaseSection";
import { Subsection } from "@/ux/previous/components/atoms/Subsection";
import { CodeSample } from "@/ux/previous/components/molecules/CodeSample";
import { TypeCard } from "@/ux/previous/components/molecules/TypeCard";
import { FAMILIES } from "./TypeBlock.logic";

export function TypeBlock() {
  return (
    <ShowcaseSection title="Tipografía">
      <div className="type-families">
        {FAMILIES.map(({ title, code, ...family }) => (
          <Subsection key={title} title={title}>
            <TypeCard {...family} sample={code ? <CodeSample /> : undefined} />
          </Subsection>
        ))}
      </div>
    </ShowcaseSection>
  );
}
