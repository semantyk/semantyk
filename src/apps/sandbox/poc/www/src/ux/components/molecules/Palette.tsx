import type { ReactNode } from "react";
import { cn } from "@semantyk/ux/lib/utils";
import { Subsection } from "@/ux/components/atoms/Subsection";

export function Palette({
  title,
  className,
  children,
}: {
  title: string;
  className?: string;
  children: ReactNode;
}) {
  return (
    <Subsection title={title}>
      <div className={className ? `palette ${className}` : "palette"}>{children}</div>
    </Subsection>
  );
}
