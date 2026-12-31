import { cn } from "@/ux/previous/lib/utils";

export function StatementCell({
  title,
  text,
  featured = false,
}: {
  title: string;
  text: string;
  featured?: boolean;
}) {
  return (
    <article className={cn("shell statement-cell", featured && "statement-cell--featured")}>
      <p className="statement">{text}</p>
      <h2 className="eyebrow">{title}</h2>
    </article>
  );
}
