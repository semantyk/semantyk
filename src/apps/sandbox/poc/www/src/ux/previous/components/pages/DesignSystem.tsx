"use client";

import { ViewTransition } from "react";
import { IdentityShowcase } from "./IdentityShowcase";
import { MandalaFrame } from "@/ux/previous/components/organisms/MandalaFrame";
import { HeaderTools } from "@/ux/previous/components/molecules/HeaderTools";
import { PageHeader } from "@/ux/previous/components/organisms/PageHeader";
import type { PreviousVersion } from "@/ux/lib/showcase-version";
import { useDesignSystem } from "./DesignSystem.hook";
import "./DesignSystem.styles.css";

/** Versiones anteriores a la v0.4. */
export function DesignSystem({ version }: { version: PreviousVersion }) {
  const tools = useDesignSystem(version);

  if (version === "0.2") {
    return (
      <ViewTransition>
        <div className="design-system design-system--frame">
          <PageHeader title="Identidad">
            <HeaderTools {...tools} />
          </PageHeader>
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
