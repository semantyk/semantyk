export function instalarTema(HS) {
  const { signal } = HS;
  const $ = HS.$;
  const html = document.documentElement, tema = $("tema");
  const sistema = matchMedia("(prefers-color-scheme: dark)");
  const temas = { light: ["Claro", "sun"], sistema: ["Sistema", "device-desktop"], dark: ["Oscuro", "moon"] };
  HS.CICLO = Object.keys(temas);
  HS.TEMA = html.dataset.tema || "sistema";
  HS.aplicaTema = () => {
    const [nombre, icono] = temas[HS.TEMA];
    html.classList.toggle("claro", HS.TEMA === "light" || HS.TEMA === "sistema" && !sistema.matches);
    html.dataset.tema = HS.TEMA;
    const css = getComputedStyle(html);
    HS.TXT = css.getPropertyValue("--text").trim();
    HS.SINF = css.getPropertyValue("--muted").trim();
    HS.fundeIcono(tema, "ti ti-" + icono);
    HS.rotula(tema, nombre);
    if (HS.tipDeGet?.() === tema) HS.muestra(tema);
  };
  sistema.addEventListener("change", () => { if (HS.TEMA === "sistema") HS.aplicaTema(); }, { signal });
  HS.aplicaTema();
  html.style.setProperty("--dis", HS.DIS + "s");
}
