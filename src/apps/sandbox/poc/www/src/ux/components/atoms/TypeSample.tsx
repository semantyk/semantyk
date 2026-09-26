export type TypeStep = { tag: string; sample: string; className: string };

export function TypeSample({ tag, sample, className }: TypeStep) {
  return (
    <div className="type-row">
      <span>{tag}</span>
      <span className={className}>{sample}</span>
    </div>
  );
}
