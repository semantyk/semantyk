import { IconPlayerPlay, IconPlayerStop } from "@tabler/icons-react";
import { Button } from "@semantyk/ux/components/atoms/Button/Button";
import { PiecesCard } from "@/ux/components/atoms/PiecesCard";
import { useEngravedScore, useRecording } from "@/ux/lib/use-score";
import "./SoundBlock.styles.css";

/** Cómo suena Semantyk: la partitura y su grabación. */
export function SoundBlock() {
  const score = useEngravedScore();
  const { audio, playing, src, toggle, onPlay, onPause } = useRecording();

  return (
    <PiecesCard className="sound-block">
      <div ref={score} role="img" aria-label="Partitura de piano" />
      <Button iconOnly aria-label={playing ? "Detener" : "Reproducir"} onClick={toggle}>
        {playing ? <IconPlayerStop aria-hidden /> : <IconPlayerPlay aria-hidden />}
      </Button>
      <audio ref={audio} src={src} preload="none" onPlay={onPlay} onPause={onPause} />
    </PiecesCard>
  );
}
