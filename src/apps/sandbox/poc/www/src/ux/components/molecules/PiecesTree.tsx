import { createContext, useContext, useEffect, useState, type PointerEvent, type ReactNode } from "react";

type Tree = {
  hovered?: string;
  setHovered: (id?: string) => void;
  hidden: readonly string[];
  setHidden: (update: (hidden: readonly string[]) => readonly string[]) => void;
};

const TreeContext = createContext<Tree | null>(null);

/** Enlaza el sidebar con el contenido: qué se señala y qué está oculto. */
export function PiecesTree({ children }: { children: ReactNode }) {
  const [hovered, setHovered] = useState<string>();
  const [hidden, setHidden] = useState<readonly string[]>([]);
  return <TreeContext value={{ hovered, setHovered, hidden, setHidden }}>{children}</TreeContext>;
}

/** Lo que necesita un elemento para señalarse junto con los de su mismo `id`. */
export function usePiecesHover(id?: string) {
  const tree = useContext(TreeContext);
  if (!tree || !id) return {};
  return {
    "data-hover": tree.hovered === id || undefined,
    onPointerEnter: ({ pointerType }: PointerEvent) => pointerType === "mouse" && tree.setHovered(id),
    onPointerLeave: () => tree.setHovered(undefined),
  };
}

/** Avisa que una sección está oculta, para que el sidebar no lleve a ella. */
export function useHidePiece(id?: string, hidden = false) {
  const setHidden = useContext(TreeContext)?.setHidden;
  useEffect(() => {
    if (!id || !hidden) return;
    setHidden?.((previous) => [...previous, id]);
    return () => setHidden?.((previous) => previous.filter((other) => other !== id));
  }, [id, hidden, setHidden]);
}

export function useIsHidden(id: string) {
  return useContext(TreeContext)?.hidden.includes(id) ?? false;
}
