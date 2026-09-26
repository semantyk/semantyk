import { Button } from "@semantyk/ux/components/atoms/Button";

const VARIANTS = [
  { label: "Default" },
  { label: "Secondary", variant: "secondary" as const },
  { label: "Outline", variant: "outline" as const },
  { label: "Ghost", variant: "ghost" as const },
  { label: "Destructive", variant: "destructive" as const },
  { label: "Link", variant: "link" as const },
];

export function ButtonShowcase() {
  return (
    <section className="block">
      <h2>Button</h2>
      <div className="button-row">
        {VARIANTS.map(({ label, variant }) => (
          <Button key={label} variant={variant}>
            {label}
          </Button>
        ))}
      </div>
    </section>
  );
}
