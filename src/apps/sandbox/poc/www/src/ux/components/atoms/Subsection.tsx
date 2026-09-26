import type { ReactNode } from "react";

export function Subsection({ title, children }: { title: string; children: ReactNode }) {
  return (
    <div className="block-subsection">
      <h3 className="subhead">{title}</h3>
      {children}
    </div>
  );
}
