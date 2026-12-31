"use client";

import Link from "next/link";
import { ViewTransition } from "react";
import { Isotipo } from "@/ux/previous/components/atoms/Isotipo";

export function InicioLink() {
  return (
    <ViewTransition name="semantyk-marca">
      <Link href="/" className="inicio-marca" aria-label="Inicio">
        <Isotipo clipId="isotipo-inicio" />
      </Link>
    </ViewTransition>
  );
}
