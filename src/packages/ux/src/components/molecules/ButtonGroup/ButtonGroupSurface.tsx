import { useLayoutEffect, type ComponentProps, type RefObject } from "react";
import { release, resize } from "../../../lib/resize";
import "./ButtonGroup.styles.css";

type ButtonGroupSurfaceProps = ComponentProps<"div"> & {
  /** El estado que da Base UI a su Popup. */
  state: { open: boolean; transitionStatus?: string };
  trigger: RefObject<HTMLElement | null>;
  list: RefObject<HTMLElement | null>;
  /** Se cierra porque se va a otra página: no se encoge, se va con ella. */
  leaving?: RefObject<boolean>;
};

/** La caja de un grupo que se abre: crece desde su botón y, al cerrarse, vuelve a él. */
export function ButtonGroupSurface({ state, trigger, list, leaving, ...props }: ButtonGroupSurfaceProps) {
  const { open } = state;
  /* Antes de esto, Base UI todavía no la pone en su lugar. */
  const placed = state.transitionStatus !== "starting";

  useLayoutEffect(() => {
    if (!trigger.current || !list.current) return;
    /* Base UI guarda la lista al cerrarla: la próxima vez se mide sin el tamaño del botón. */
    if (!placed) return release(list.current);
    if (!open && leaving?.current) return;
    resize({
      trigger: trigger.current,
      list: list.current,
      selected: list.current.querySelector("[aria-selected='true']"),
      closing: !open,
    });
  }, [open, placed, trigger, list, leaving]);

  return <div {...props} className="button-group-surface" />;
}
