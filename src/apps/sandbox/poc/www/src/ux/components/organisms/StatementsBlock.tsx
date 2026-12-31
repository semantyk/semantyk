import { PiecesBadge } from "@/ux/components/atoms/PiecesBadge";
import { PiecesCard } from "@/ux/components/atoms/PiecesCard";
import { STATEMENTS } from "@/ux/lib/statements";
import "./StatementsBlock.styles.css";

export function StatementsBlock() {
  return (
    <div className="statements-block">
      {STATEMENTS.map(({ title, text, featured }) => (
        <PiecesCard key={title} data-featured={featured}>
          <p>{text}</p>
          <PiecesBadge>{title}</PiecesBadge>
        </PiecesCard>
      ))}
    </div>
  );
}
