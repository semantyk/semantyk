import { StatementCell } from "@/ux/previous/components/atoms/StatementCell";
import { STATEMENTS } from "@/ux/lib/statements";

export function PhilosophyBlock() {
  return (
    <div className="statement-grid">
      {STATEMENTS.map((statement) => (
        <StatementCell key={statement.title} {...statement} />
      ))}
    </div>
  );
}
