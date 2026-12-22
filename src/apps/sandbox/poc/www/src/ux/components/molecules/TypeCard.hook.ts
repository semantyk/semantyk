/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `TypeCard.hook.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the `TypeCard.hook.ts` module.

@created: 2026-12-20 01:12
@modified: 2026-12-20 01:12

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

"use client";

import { useLayoutEffect, useRef } from "react";

/** Por debajo de esto la muestra puede partir línea en vez de seguir encogiendo. */
const FLOOR = 0.62;

function samplesOf(block: HTMLElement) {
  return [...block.querySelectorAll<HTMLElement>(".type-row > :last-child")];
}

/** Cada bloque conserva su escala: el factor lo marca la muestra que menos cabe. */
function fitBlock(block: HTMLElement) {
  const samples = samplesOf(block);
  const ideals = samples.map((sample) => {
    sample.style.fontSize = "";
    sample.style.whiteSpace = "nowrap";
    return Number.parseFloat(getComputedStyle(sample).fontSize);
  });

  const blockStyle = getComputedStyle(block);
  const inner =
    block.clientWidth - Number.parseFloat(blockStyle.paddingLeft) - Number.parseFloat(blockStyle.paddingRight);

  const ratios = samples.map((sample, index) => {
    const ideal = ideals[index];
    const row = sample.parentElement;
    const rowStyle = row ? getComputedStyle(row) : null;
    const stacked = rowStyle ? rowStyle.gridTemplateColumns.trim().split(/\s+/).length === 1 : false;
    const tag = row?.firstElementChild;
    const gap = rowStyle ? Number.parseFloat(rowStyle.columnGap) || 0 : 0;
    const tagWidth = !stacked && tag instanceof HTMLElement ? tag.getBoundingClientRect().width : 0;
    const available = inner - tagWidth - gap;
    const natural = sample.scrollWidth;
    if (!ideal || available <= 0 || natural <= available + 0.5) return 1;
    return Math.max(FLOOR, available / natural);
  });

  const ratio = Math.min(1, ...ratios);
  samples.forEach((sample, index) => {
    let size = ideals[index] * ratio;
    sample.style.whiteSpace = "nowrap";
    sample.style.fontSize = `${size}px`;
    if (sample.scrollWidth > sample.clientWidth + 0.5) {
      size = Math.max(ideals[index] * FLOOR, size * (sample.clientWidth / sample.scrollWidth));
      sample.style.fontSize = `${size}px`;
    }
    sample.style.whiteSpace = sample.scrollWidth > sample.clientWidth + 0.5 ? "normal" : "nowrap";
  });
}

function fitCard(card: HTMLElement) {
  card.querySelectorAll<HTMLElement>(".type-block").forEach(fitBlock);
}

export function useTypeCardFit() {
  const card = useRef<HTMLElement>(null);

  useLayoutEffect(() => {
    const el = card.current;
    if (!el) return;

    let frame = 0;
    const schedule = () => {
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(() => fitCard(el));
    };

    fitCard(el);
    const observer = new ResizeObserver(schedule);
    observer.observe(el);

    document.fonts?.ready.then(schedule);
    document.fonts?.addEventListener("loadingdone", schedule);

    return () => {
      cancelAnimationFrame(frame);
      observer.disconnect();
      document.fonts?.removeEventListener("loadingdone", schedule);
    };
  }, []);

  return card;
}
