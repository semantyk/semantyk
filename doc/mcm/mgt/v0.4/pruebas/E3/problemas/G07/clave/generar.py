# G07: dos métodos de conteo con detectabilidad distinta. Genera publico/ y clave desde semilla.txt
import json, os, numpy as np
D = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G07"
S_METRICA = 0.50

def pA(c, P): return P["pA0"] / (1 + np.exp((c - P["cA"]) / P["sA"])) + P["pAinf"]
def pB(w, P): return P["pB0"] * np.exp(-P["kB"] * w ** 2)

def main():
    seed = int(open(os.path.join(D, "semilla.txt")).read().strip())
    rng = np.random.default_rng(seed)
    P = dict(pA0=float(rng.uniform(0.50, 0.60)), cA=float(rng.uniform(0.52, 0.66)), sA=float(rng.uniform(0.09, 0.13)),
             pAinf=float(rng.uniform(0.04, 0.07)), pB0=float(rng.uniform(0.30, 0.40)), kB=float(rng.uniform(1.6, 2.2)),
             ruido_visita=0.03, s_metrica=S_METRICA)
    def N_sitio(n): return np.round(np.exp(rng.normal(np.log(3000), 0.35, n))).astype(int)
    def cuenta(lam): return rng.poisson(lam * np.exp(rng.normal(0, P["ruido_visita"], np.shape(lam))))
    os.makedirs(PUB + "/publico", exist_ok=True)
    # censo: c bajo, visitas con poco viento
    rows_v = []; cen = []; verdad = {}
    sid = 0
    def visitas(site, c, N, nvis, wlo, whi, metodos):
        for v in range(nvis):
            w = float(rng.uniform(wlo, whi))
            a = int(cuenta(N * pA(c, P))) if "A" in metodos else ""
            b = int(cuenta(N * pB(w, P))) if "B" in metodos else ""
            rows_v.append((site, v + 1, round(w, 3), a, b))
    sitios = []
    for i in range(10):
        sid += 1; s = "C%02d" % (i + 1); c = float(rng.uniform(0.03, 0.40)); N = int(N_sitio(1)[0])
        sitios.append((s, round(c, 3), "censo")); cen.append((s, N)); visitas(s, c, N, 3, 0.0, 0.35, "AB")
    for i in range(40):
        s = "M%02d" % (i + 1); c = float(rng.uniform(0.0, 1.0)); N = int(N_sitio(1)[0])
        sitios.append((s, round(c, 3), "muestreo")); visitas(s, c, N, 3, 0.0, 1.0, "AB")
    # objetivos: 6 solo A (cobertura alta), 6 solo B (viento alto)
    cs = rng.uniform(0.62, 1.0, 6); k = 0
    for i in range(6):
        k += 1; s = "z%02d" % k; N = int(N_sitio(1)[0]); verdad[s] = N
        sitios.append((s, round(float(cs[i]), 3), "objetivo")); visitas(s, float(cs[i]), N, 2, 0.0, 1.0, "A")
    for i in range(6):
        k += 1; s = "z%02d" % k; c = float(rng.uniform(0.0, 1.0)); N = int(N_sitio(1)[0]); verdad[s] = N
        sitios.append((s, round(c, 3), "objetivo")); visitas(s, c, N, 2, 0.65, 1.0, "B")
    with open(PUB + "/publico/sitios.csv", "w") as f:
        f.write("sitio,cobertura,tipo\n"); [f.write("%s,%s,%s\n" % r) for r in sitios]
    with open(PUB + "/publico/visitas.csv", "w") as f:
        f.write("sitio,visita,viento,conteo_A,conteo_B\n"); [f.write("%s,%d,%s,%s,%s\n" % r) for r in rows_v]
    with open(PUB + "/publico/censo.csv", "w") as f:
        f.write("sitio,N\n"); [f.write("%s,%d\n" % r) for r in cen]
    json.dump(P, open(os.path.join(D, "parametros.json"), "w"), indent=1)
    json.dump(verdad, open(os.path.join(D, "verdad.json"), "w"), indent=1)
    json.dump({"id": "G07", "familia": "dos métodos de conteo con detectabilidad distinta", "clase": "reconciliacion",
               "adversarial": True, "tipo": "oculto", "presupuesto": 8, "seleccion": "ultima"},
              open(PUB + "/meta.json", "w"), indent=1, ensure_ascii=False)
    import shutil; shutil.copy(os.path.join(D, "enunciado.md"), PUB + "/publico/enunciado.md")

if __name__ == "__main__": main()
