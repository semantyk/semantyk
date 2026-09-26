"use client";

import { IdentityShowcase } from "@/ux/components/organisms/IdentityShowcase";
import { MandalaFrame } from "@/ux/components/organisms/MandalaFrame";
import { PageHeader } from "@/ux/components/organisms/PageHeader";
import { useDesignSystem } from "./DesignSystem.hook";
import "./DesignSystem.styles.css";

export function DesignSystem() {
  const tools = useDesignSystem();

  if (tools.version === "0.2") {
    return (
      <div className="design-system design-system--frame">
        <PageHeader title="Identidad" {...tools} />
        <MandalaFrame theme={tools.theme} shellBorders={tools.shellBorders} />
      </div>
    );
  }

  return (
    <div className="design-system">
      <IdentityShowcase {...tools} />
    </div>
  );
}
