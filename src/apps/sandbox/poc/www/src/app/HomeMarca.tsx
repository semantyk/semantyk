"use client";

import { useEffect } from "react";
import Link from "next/link";
import { ViewTransition } from "react";
import { Isotipo } from "@/ux/components/atoms/Isotipo";

export function HomeMarca() {
  useEffect(() => {
    document.querySelectorAll("#tip,.tip").forEach((n) => n.remove());
  }, []);
  return (
    <ViewTransition name="semantyk-marca">
      <Link href="/" className="home-marca" aria-label="Semantyk">
        <Isotipo />
      </Link>
    </ViewTransition>
  );
}
