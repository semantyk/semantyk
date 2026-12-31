type Resize = {
  /** El botón del que sale la lista, y al que vuelve. */
  trigger: HTMLElement;
  /** La lista ya en su lugar. Lo que crece es la caja que la contiene. */
  list: HTMLElement;
  /** La opción elegida: sale encimada en el botón, ícono sobre ícono. */
  selected?: Element | null;
  closing?: boolean;
};

const running = new WeakMap<HTMLElement, Animation[]>();

/** Suelta lo que quedó puesto al cerrarse. */
export function release(list: HTMLElement) {
  for (const animation of running.get(list) ?? []) animation.cancel();
  running.delete(list);
}

const px = (...lengths: number[]) => lengths.map((length) => `${length}px`).join(" ");

/** De dónde sale la caja en un eje: del botón o, si abre a un lado de él, de su orilla más cercana. */
function edges(from: [number, number], to: [number, number]) {
  if (from[1] <= to[0]) return [to[0], to[0]];
  if (from[0] >= to[1]) return [to[1], to[1]];
  return from;
}

/** Cuánto mover `to` para que su centro quede en el de `from`. */
function offset(from: Element, to: Element) {
  const [a, b] = [from.getBoundingClientRect(), to.getBoundingClientRect()];
  return { x: a.left + a.width / 2 - b.left - b.width / 2, y: a.top + a.height / 2 - b.top - b.height / 2 };
}

/** Lo primero que tienen en común el botón y la opción elegida, como su ícono. */
function shared(trigger: Element, selected?: Element | null) {
  for (const to of selected?.children ?? []) {
    const from = [...trigger.children].find(({ tagName }) => tagName === to.tagName);
    if (from?.getClientRects().length) return offset(from, to);
  }
}

/** Un botón crece hasta ser su lista, y al cerrarse la lista vuelve a ser el botón. A medio camino, se regresa. */
export function resize({ trigger, list, selected, closing }: Resize): Animation {
  const current = running.get(list);
  if (current?.[0].playState === "running") {
    for (const animation of current) animation.reverse();
    return current[0];
  }

  /* Primero se mide todo y luego se mueve. */
  const surface = list.parentElement!;
  const [css, button, end] = [surface, trigger, list].map((element) => getComputedStyle(element));
  const [start, to] = [trigger, surface].map((element) => element.getBoundingClientRect());
  const [top, bottom] = edges([start.top, start.bottom], [to.top, to.bottom]);
  const [left, right] = edges([start.left, start.right], [to.left, to.right]);
  const margin = (side: "Top" | "Right" | "Bottom" | "Left") => parseFloat(css[`margin${side}`]);
  const origin = shared(trigger, selected);
  const { x, y } = origin ?? { x: 0, y: 0 };

  const moves: [Element, PropertyIndexedKeyframes][] = [
    [surface, {
      overflow: ["clip", "clip"],
      width: [px(right - left), px(to.width)],
      height: [px(bottom - top), px(to.height)],
      /* Lo que le falta de tamaño lo lleva de margen: ocupa siempre lo mismo y nadie la reacomoda. */
      margin: [
        px(
          margin("Top") + top - to.top,
          margin("Right") + to.right - right,
          margin("Bottom") + to.bottom - bottom,
          margin("Left") + left - to.left,
        ),
        px(margin("Top"), margin("Right"), margin("Bottom"), margin("Left")),
      ],
      borderRadius: [button.borderTopLeftRadius, end.borderTopLeftRadius],
      cornerShape: [button.getPropertyValue("corner-shape"), end.getPropertyValue("corner-shape")],
    }],
    /* La lista se mueve completa, sin encogerse: la caja la va descubriendo. Con `translate` iría en otro hilo que el
       tamaño de la caja, desfasada, y rebotaría. */
    [list, {
      position: ["relative", "relative"],
      width: [px(to.width), px(to.width)],
      height: [px(to.height), px(to.height)],
      maxHeight: ["none", "none"],
      left: [px(to.left - left + x), "0px"],
      top: [px(to.top - top + y), "0px"],
    }],
  ];
  if (selected && origin) {
    /* El botón todavía no tiene el fondo de una opción elegida. */
    const { backgroundColor, backdropFilter } = getComputedStyle(selected);
    moves.push([selected, { backgroundColor: ["transparent", backgroundColor], backdropFilter: ["none", backdropFilter] }]);
  } else {
    /* Sin nada en común, uno releva al otro. */
    for (const child of list.children) moves.push([child, { opacity: [0, 1] }]);
    if (button.visibility === "hidden") {
      for (const child of trigger.children) {
        moves.push([child, { visibility: ["visible", "visible"], opacity: [Number(getComputedStyle(child).opacity), 0] }]);
      }
    }
  }

  const timing: KeyframeAnimationOptions = {
    duration: parseFloat(css.getPropertyValue("--duration-resize")) * 1000,
    easing: css.getPropertyValue("--ease"),
    direction: closing ? "reverse" : "normal",
    /* Al terminar, solo se queda puesto el tamaño del botón: la lista abierta es la de los estilos. */
    fill: closing ? "forwards" : "backwards",
  };
  const animations = moves.map(([element, keyframes]) => element.animate(keyframes, timing));
  running.set(list, animations);
  return animations[0];
}
