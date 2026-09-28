/*–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `ScoreSample.hook.ts`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the `ScoreSample.hook.ts` module.

@created: 2026-09-28 10:20
@modified: 2026-09-28 10:20

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––*/

"use client";

import { useEffect, useRef, useState } from "react";
import { drawScore } from "@/ux/lib/score";

const RECORDING = "/audio/demo-a.m4a?v=d3";
const PAINT_DELAY = 100;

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

    paint();
    const observer = new ResizeObserver(() => {
      window.clearTimeout(timer);
      timer = window.setTimeout(paint, PAINT_DELAY);
    });
    observer.observe(el);

    return () => {
      request += 1;
      window.clearTimeout(timer);
      observer.disconnect();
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
