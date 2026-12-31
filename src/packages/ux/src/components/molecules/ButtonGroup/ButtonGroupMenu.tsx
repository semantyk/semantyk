import { Menu } from "@base-ui/react/menu";
import { useRef, type ReactElement } from "react";
import { buttonClass, type ButtonLook } from "../../atoms/Button/Button";
import { openOnRelease } from "./ButtonGroup.hook";
import { ButtonGroupList } from "./ButtonGroupList";
import { ButtonGroupSurface } from "./ButtonGroupSurface";

export type ButtonGroupMenuProps = Pick<ButtonLook, "variant"> & {
  /** Texto del botón. No cambia: aquí no se elige, se va a otra página. */
  label: string;
  /** `link` es el enlace sin contenido, como `<Link href="/" />`. */
  options: readonly { label: string; link: ReactElement }[];
  /** Abre al pasar el mouse. El clic siempre funciona. */
  openOnHover?: boolean;
  /** El botón se queda fijo al deslizar la página, y su menú con él. */
  fixed?: boolean;
};

/** Un botón que abre un grupo de enlaces. Sin enlaces, sale desactivado. */
export function ButtonGroupMenu({ label, options, openOnHover, fixed, variant }: ButtonGroupMenuProps) {
  const triggerRef = useRef<HTMLButtonElement>(null);
  const listRef = useRef<HTMLDivElement>(null);
  const leaving = useRef(false);

  return (
    <Menu.Root
      modal={false}
      highlightItemOnHover={false}
      disabled={!options.length}
      onOpenChange={(_, { reason }) => { leaving.current = reason === "item-press"; }}
    >
      <Menu.Trigger
        {...openOnRelease}
        ref={triggerRef}
        openOnHover={openOnHover}
        delay={0}
        className={buttonClass({ variant })}
      >
        {label}
      </Menu.Trigger>
      <Menu.Portal>
        <Menu.Positioner positionMethod={fixed ? "fixed" : "absolute"}>
          <Menu.Popup
            render={(props, state) => (
              <ButtonGroupSurface {...props} state={state} trigger={triggerRef} list={listRef} leaving={leaving} />
            )}
          >
            <ButtonGroupList ref={listRef} floating orientation="vertical" variant={variant}>
              {options.map((option) => (
                <Menu.LinkItem
                  key={option.label}
                  closeOnClick
                  render={option.link}
                  className={buttonClass({ variant })}
                >
                  {option.label}
                </Menu.LinkItem>
              ))}
            </ButtonGroupList>
          </Menu.Popup>
        </Menu.Positioner>
      </Menu.Portal>
    </Menu.Root>
  );
}
