// También se ejecuta en línea antes de hidratar. No capturar datos del módulo.
export function aplicaTemaMgt() {
  const html = document.documentElement;
  let tema = "sistema";
  let tab = "3";
  try {
    const s = JSON.parse(localStorage.getItem("hiperesfera") || "null");
    if (s && (s.tema === "light" || s.tema === "dark")) tema = s.tema;
    if (s && s.v === 2 && s.tab === 4) tab = "4";
  } catch {
    // Sin almacenamiento o con datos inválidos: Sistema y Sandbox.
  }
  const claro = tema === "light" ||
    (tema === "sistema" && !matchMedia("(prefers-color-scheme: dark)").matches);
  html.classList.toggle("claro", claro);
  Object.assign(html.dataset, { tema, tab, cero: "1" });
}
