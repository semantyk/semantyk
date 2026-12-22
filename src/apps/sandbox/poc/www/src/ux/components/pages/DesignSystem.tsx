"use client";

import { ViewTransition } from "react";
import { IdentityShowcase } from "./IdentityShowcase";
import { MandalaFrame } from "@/ux/components/organisms/MandalaFrame";
import { PageHeader } from "@/ux/components/organisms/PageHeader";
import { useDesignSystem } from "./DesignSystem.hook";
import "./DesignSystem.styles.css";

export function DesignSystem() {
  const tools = useDesignSystem();

  if (tools.version === "0.2") {
    return (
      <ViewTransition>
        <div className="design-system design-system--frame">
          <PageHeader title="Identidad" {...tools} />
          <MandalaFrame theme={tools.theme} shellBorders={tools.shellBorders} />
        </div>
      </ViewTransition>
    );
  }

  return (
    <ViewTransition>
      <div className="design-system">
        <IdentityShowcase {...tools} />
      </div>
    </ViewTransition>
  );
}
