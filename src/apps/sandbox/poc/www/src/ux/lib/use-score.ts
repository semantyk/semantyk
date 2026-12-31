/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `use-score.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file engraves the score and plays its recording.

@created: 2026-09-28 10:20
@modified: 2026-09-28 10:20

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

import { useEffect, useRef, useState } from "react";
import { drawScore } from "./score";

const RECORDING = "/audio/demo-a.m4a?v=d3";
const PAINT_DELAY = 100;

/** Dibuja la partitura al ancho de su caja. Espera a que esté cerca: su grabador pesa. */
export function useEngravedScore() {
  const host = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const el = host.current;
    if (!el) return;

    let request = 0;
    let timer = 0;

    const paint = () => {
      const width = el.clientWidth;
      if (!width) return;
      const id = ++request;
      void drawScore(width).then(
        (markup) => {
          if (id === request) el.innerHTML = markup;
        },
        () => undefined,
      );
    };

    const resize = new ResizeObserver(() => {
      window.clearTimeout(timer);
      timer = window.setTimeout(paint, PAINT_DELAY);
    });
    const near = new IntersectionObserver(
      ([entry]) => {
        if (!entry.isIntersecting) return;
        near.disconnect();
        paint();
        resize.observe(el);
      },
      { rootMargin: "100%" },
    );
    near.observe(el);

    return () => {
      request += 1;
      window.clearTimeout(timer);
      near.disconnect();
      resize.disconnect();
    };
  }, []);

  return host;
}

export function useRecording() {
  const audio = useRef<HTMLAudioElement>(null);
  const [playing, setPlaying] = useState(false);

  function toggle() {
    const el = audio.current;
    if (!el) return;
    const started = el.paused;
    el.pause();
    el.currentTime = 0;
    if (started) void el.play();
  }

  return {
    src: RECORDING,
    audio,
    playing,
    toggle,
    onPlay: () => setPlaying(true),
    onPause: () => setPlaying(false),
  };
}
