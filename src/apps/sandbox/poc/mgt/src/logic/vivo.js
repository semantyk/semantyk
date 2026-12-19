export let HS = {};

export function nuevoMontaje() {
  HS.detener?.();
  const ctl = new AbortController();
  function detener() {
    if (ctl.signal.aborted) return;
    ctl.abort();
    if (HS === montaje) HS = {};
  }
  const montaje = { signal: ctl.signal, detener };
  HS = montaje;
  return montaje;
}
