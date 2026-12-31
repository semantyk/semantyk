import type { ReactNode } from "react";
import { InicioLink } from "@/ux/previous/components/atoms/InicioLink";

export type PageHeaderProps = {
  title: string;
  /** Herramientas de la derecha. */
  children: ReactNode;
};

export function PageHeader({ title, children }: PageHeaderProps) {
  return (
    <header className="page-header">
      <div className="page-header-start">
        <InicioLink />
        <h1>{title}</h1>
      </div>
      {children}
    </header>
  );
}
