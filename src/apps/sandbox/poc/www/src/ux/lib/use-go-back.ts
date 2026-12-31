import { useRouter } from "next/navigation";

/** Regresa a la página anterior del sitio, donde se quedó; si se llegó directo, a Inicio. */
export function useGoBack() {
  const router = useRouter();
  return () => {
    // Va a ella como a cualquier enlace: `router.back()` cambiaría de golpe, sin transición.
    const { navigation } = window;
    const previous = navigation?.entries()[(navigation.currentEntry?.index ?? 0) - 1]?.url;
    router.push(previous ?? "/", { scroll: false });
  };
}
