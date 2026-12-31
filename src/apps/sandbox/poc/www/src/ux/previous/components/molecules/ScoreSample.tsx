"use client";

import { Button } from "@/ux/previous/components/atoms/Button";
import { IconPlayerPlay, IconPlayerStop } from "@tabler/icons-react";
import { useEngravedScore, useRecording } from "@/ux/lib/use-score";

export function ScoreSample() {
  const host = useEngravedScore();
  const recording = useRecording();

  return (
    <div className="score-stage">
      <Button
        type="button"
        variant="outline"
        size="icon"
        className="tool tool-icon"
        aria-label={recording.playing ? "Detener" : "Reproducir"}
        aria-pressed={recording.playing}
        onClick={recording.toggle}
      >
        {recording.playing ? <IconPlayerStop aria-hidden /> : <IconPlayerPlay aria-hidden />}
      </Button>
      <div ref={host} className="score-host" role="img" aria-label="Boceto de piano" />
      <audio
        ref={recording.audio}
        hidden
        src={recording.src}
        preload="none"
        onPlay={recording.onPlay}
        onPause={recording.onPause}
      />
    </div>
  );
}
