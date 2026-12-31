import { Isotipo } from "@semantyk/ux/components/atoms/Isotipo/Isotipo";
import "./BrandBlock.styles.css";

/** Quiénes somos, de un vistazo: logo, nombre y slogan. */
export function BrandBlock() {
  return (
    <div className="brand-block">
      <Isotipo />
      <p>Semantyk</p>
      <p>Curiosidad y asombro</p>
    </div>
  );
}
