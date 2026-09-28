import { Divider } from "@/ux/components/atoms/Divider";
import { ShowcaseFooter } from "@/ux/components/molecules/ShowcaseFooter";
import { AudioBlock } from "@/ux/components/organisms/AudioBlock";
import { BrandBlock } from "@/ux/components/organisms/BrandBlock";
import { ColorBlock } from "@/ux/components/organisms/ColorBlock";
import { PageHeader } from "@/ux/components/organisms/PageHeader";
import { PhilosophyBlock } from "@/ux/components/organisms/PhilosophyBlock";
import { TypeBlock } from "@/ux/components/organisms/TypeBlock";
import type { HeaderToolsProps } from "@/ux/components/molecules/HeaderTools";

export function IdentityShowcase(props: HeaderToolsProps) {
  return (
    <>
      <div className="page-stack">
        <PageHeader title="Nuestra identidad" {...props} />
        <BrandBlock />
        <Divider>01 • FILOSOFÍA</Divider>
        <PhilosophyBlock />
        <Divider>02 • VISUAL</Divider>
        <ColorBlock />
        <TypeBlock />
        <Divider>03 • AUDITIVA</Divider>
        <AudioBlock />
      </div>
      <ShowcaseFooter />
    </>
  );
}
