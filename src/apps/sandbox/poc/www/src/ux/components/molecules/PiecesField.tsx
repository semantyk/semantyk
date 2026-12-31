import { Field } from "@base-ui/react/field";
import "./PiecesField.styles.css";

type PiecesFieldProps = Field.Control.Props & { label: string };

/** Un dato por llenar, con su nombre. Provisional hasta tener el componente Campo de texto. */
export function PiecesField({ label, ...props }: PiecesFieldProps) {
  return (
    <Field.Root className="pieces-field">
      <Field.Label>{label}</Field.Label>
      <Field.Control {...props} className="interactive" />
    </Field.Root>
  );
}
