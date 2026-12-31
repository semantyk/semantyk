import { IconUser } from "@tabler/icons-react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { ViewTransition } from "react";
import { buttonClass } from "@semantyk/ux/components/atoms/Button/Button";
import { Isotipo } from "@semantyk/ux/components/atoms/Isotipo/Isotipo";
import { ButtonGroupList } from "@semantyk/ux/components/molecules/ButtonGroup/ButtonGroupList";
import { ButtonGroupMenu } from "@semantyk/ux/components/molecules/ButtonGroup/ButtonGroupMenu";
import { PiecesTheme } from "@/ux/components/atoms/PiecesTheme";
import "./PiecesNavbar.styles.css";

const SECTIONS = [
  { label: "Productos", options: [] },
  { label: "Servicios", options: [] },
  { label: "Soluciones", options: [{ label: "MGT", link: <Link href="/mgt" /> }] },
  { label: "Nosotros", options: [{ label: "Identidad", link: <Link href="/identity" /> }] },
];

/** Barra de la v0.4, igual en todas las páginas. Provisional hasta tener el componente Navbar. */
export function PiecesNavbar() {
  /** El acceso está abierto encima de la página. */
  const covered = usePathname() === "/login";

  return (
    <ViewTransition name="semantyk-barra" share="stays" update="none">
      <nav className="pieces-navbar" aria-label="Principal">
        {/* Solo hay un logo a la vez: con el acceso abierto, vuela para allá y aquí queda su lugar. */}
        {covered ? <span /> : (
          <ViewTransition name="semantyk-marca" share="stays">
            <Link href="/" className={buttonClass({ iconOnly: true })} aria-label="Inicio">
              <Isotipo />
            </Link>
          </ViewTransition>
        )}
        <ButtonGroupList role="group" aria-label="Secciones" variant="ghost">
          {SECTIONS.map((section) => (
            <ButtonGroupMenu key={section.label} {...section} openOnHover fixed variant="ghost" />
          ))}
        </ButtonGroupList>
        <ButtonGroupList role="group" aria-label="Preferencias" variant="ghost">
          <PiecesTheme variant="ghost" />
          <Link href="/login" className={buttonClass({ variant: "ghost", iconOnly: true })} aria-label="Acceder">
            <IconUser aria-hidden />
          </Link>
        </ButtonGroupList>
      </nav>
    </ViewTransition>
  );
}
