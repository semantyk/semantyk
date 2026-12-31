import { Divider } from "@/ux/previous/components/atoms/Divider";
import { ShowcaseFooter } from "@/ux/previous/components/molecules/ShowcaseFooter";
import { AudioBlock } from "@/ux/previous/components/organisms/AudioBlock";
import { BrandBlock } from "@/ux/previous/components/organisms/BrandBlock";
import { ColorBlock } from "@/ux/previous/components/organisms/ColorBlock";
import { PageHeader } from "@/ux/previous/components/organisms/PageHeader";
import { PhilosophyBlock } from "@/ux/previous/components/organisms/PhilosophyBlock";
import { TypeBlock } from "@/ux/previous/components/organisms/TypeBlock";
import { HeaderTools, type HeaderToolsProps } from "@/ux/previous/components/molecules/HeaderTools";

export function IdentityShowcase(props: HeaderToolsProps) {
  return (
    <>
      <div className="page-stack">
        <PageHeader title="Nuestra identidad">
          <HeaderTools {...props} />
        </PageHeader>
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
