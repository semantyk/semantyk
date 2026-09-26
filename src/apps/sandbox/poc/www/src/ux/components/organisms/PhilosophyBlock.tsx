import { StatementCell } from "@/ux/components/atoms/StatementCell";

const STATEMENTS = [
  { title: "Misión", text: "Impulsar y desarrollar tecnologías significativas que habiliten equilibrios sostenibles." },
  { title: "Propósito", text: "Inspirar curiosidad\ny encarnar el asombro.", featured: true },
  { title: "Visión", text: "Un mundo atento y conectado por el conocimiento, en armonía con la naturaleza." },
];

export function PhilosophyBlock() {
  return (
    <div className="statement-grid">
      {STATEMENTS.map((statement) => (
        <StatementCell key={statement.title} {...statement} />
      ))}
    </div>
  );
}
