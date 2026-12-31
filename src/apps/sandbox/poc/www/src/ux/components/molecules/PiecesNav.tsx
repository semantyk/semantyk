import type { ComponentType, ReactNode } from "react";
import type { Size } from "@semantyk/ux/types/scale";
import { useCurrentSection } from "./PiecesNav.hook";
import { PiecesTitle } from "./PiecesTitle";
import { useIsHidden } from "./PiecesTree";
import "./PiecesNav.styles.css";

export type Piece = {
  id: string;
  title: string;
  /** Lo que enseña. Si además tiene `children`, él mismo dibuja sus secciones. */
  Block?: ComponentType;
  children?: Piece[];
};

/** Ya hay algo que ver en ella. Si no, sale desactivada. */
export const isReady = ({ Block, children }: Piece): boolean => Boolean(Block ?? children?.some(isReady));

type NavLinkProps = { id: string; current?: string; size?: Size; pending?: boolean; children: ReactNode };

/** Solo lleva a su sección: abrir y cerrar es del contenido. */
function NavLink({ id, current, size, pending, children }: NavLinkProps) {
  const hidden = useIsHidden(id);
  const disabled = pending || hidden;

  return (
    <PiecesTitle
      as="a"
      piece={id}
      size={size}
      href={disabled ? undefined : `#${id}`}
      aria-disabled={disabled}
      aria-current={id === current ? "location" : undefined}
    >
      {children}
    </PiecesTitle>
  );
}

export function PiecesNav({ pieces }: { pieces: Piece[] }) {
  // Vive aquí para que, al deslizar, solo se actualice el sidebar.
  const current = useCurrentSection();

  return (
    <nav className="pieces-nav" aria-label="Piezas">
      {pieces.map((identity) => (
        <section key={identity.id}>
          <h2>
            <NavLink id={identity.id} current={current} size="lg" pending={!isReady(identity)}>
              {identity.title}
            </NavLink>
          </h2>
          <div>
            {identity.children?.map((section) => (
              <section key={section.id}>
                <h3>
                  <NavLink id={section.id} current={current} size="sm" pending={!isReady(section)}>
                    {section.title}
                  </NavLink>
                </h3>
                <div>
                  {section.children?.map((piece) => (
                    <NavLink key={piece.id} id={piece.id} current={current} pending={!section.Block && !isReady(piece)}>
                      {piece.title}
                    </NavLink>
                  ))}
                </div>
              </section>
            ))}
          </div>
        </section>
      ))}
    </nav>
  );
}
