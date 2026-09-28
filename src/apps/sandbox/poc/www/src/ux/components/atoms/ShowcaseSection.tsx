import type { ReactNode } from "react";

export function ShowcaseSection({ title, children }: { title: string; children: ReactNode }) {
  return (
    <section className="shell block" data-shell="">
      <h2>{title}</h2>
      <div className="block-body">{children}</div>
    </section>
  );
}
