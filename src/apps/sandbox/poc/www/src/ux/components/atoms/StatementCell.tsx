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
    <article className={featured ? "statement-cell statement-cell--featured" : "statement-cell"}>
      <p className="statement">{text}</p>
      <h2>{title}</h2>
    </article>
  );
}
