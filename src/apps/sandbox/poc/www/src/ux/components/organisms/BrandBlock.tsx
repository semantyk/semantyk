import { Isotipo } from "@/ux/components/atoms/Isotipo";

export function BrandBlock() {
  return (
    <div className="brand">
      <Isotipo />
      <div className="brand-lockup">
        <p className="brand-name">Semantyk</p>
        <p className="brand-lema eyebrow">Curiosidad y asombro</p>
      </div>
    </div>
  );
}
