import type { BaseUIEvent } from "@base-ui/react/types";
import { useRef, useState, type PointerEvent, type SyntheticEvent } from "react";

const prevent = (event: BaseUIEvent<SyntheticEvent>) => event.preventBaseUIHandler();

/** Base UI abre al presionar. Sin eso queda el clic, que abre al soltar, como un botón. */
export const openOnRelease = { onPointerDown: prevent, onMouseDown: prevent };

/** Tiempo para pasar del botón a la lista, y para no confundir un solo gesto con dos. */
const GRACE = 200;

/** Abre al pasar el mouse. El Menu de Base UI ya lo trae; su Select no. */
export function useHoverOpen(enabled = false) {
  const [open, setOpenState] = useState(false);
  const closing = useRef<ReturnType<typeof setTimeout>>(undefined);
  const changedAt = useRef(0);

  const setOpen = (next: boolean) => {
    clearTimeout(closing.current);
    changedAt.current = performance.now();
    setOpenState(next);
  };
  const recent = () => performance.now() - changedAt.current < GRACE;

  const hover = (handle: () => void) => (event: PointerEvent) => {
    if (enabled && event.pointerType === "mouse") handle();
  };
  const onPointerLeave = hover(() => {
    clearTimeout(closing.current);
    closing.current = setTimeout(() => setOpen(false), GRACE);
  });

  return {
    open,
    setOpen,
    /** El clic que acompaña al hover no debe cerrar lo que acaba de abrirse. */
    justHovered: () => enabled && open && recent(),
    trigger: {
      /* Al cerrarse la lista, el mouse queda sobre el botón: eso no es volver a entrar. */
      onPointerEnter: hover(() => (open ? clearTimeout(closing.current) : !recent() && setOpen(true))),
      onPointerLeave,
    },
    popup: { onPointerEnter: hover(() => clearTimeout(closing.current)), onPointerLeave },
  };
}
