# G09: extrapolar a un tamaño no observado con una invariante de escala compartida. Genera publico/ y clave.
import json, os, shutil, numpy as np
D = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G09"
S_METRICA = 0.65

def y(t, L, P):
    u = t / L ** P["b"]
    return P["A"] * L ** P["a"] * u ** P["p"] / (1 + u) ** (P["p"] + P["r"])

def main():
    rng = np.random.default_rng(int(open(os.path.join(D, "semilla.txt")).read().strip()))
    P = dict(A=float(rng.uniform(2, 5)), a=float(rng.uniform(0.3, 0.7)), b=float(rng.uniform(1.6, 2.2)),
             p=float(rng.uniform(0.9, 1.4)), r=float(rng.uniform(0.5, 0.9)), L1=1.0, L2=3.0, L3=8.0,
             ruido_rel=0.015, s_metrica=S_METRICA)
    os.makedirs(PUB + "/publico", exist_ok=True)
    def serie(L, ulo, uhi, n):
        u = np.sort(np.exp(rng.uniform(np.log(ulo), np.log(uhi), n))); t = u * L ** P["b"]
        t = np.array([float("%.4g" % v) for v in t])
        return t, y(t, L, P) * (1 + rng.normal(0, P["ruido_rel"], n))
    t1, y1 = serie(P["L1"], 0.05, 4.0, 35); t2, y2 = serie(P["L2"], 0.4, 40.0, 35)
    with open(PUB + "/publico/mediciones.csv", "w") as f:
        f.write("L,t,y\n")
        for L, tt, yy in [(1.0, t1, y1), (3.0, t2, y2)]:
            [f.write("%.1f,%.4g,%.6g\n" % (L, a, b)) for a, b in zip(tt, yy)]
    uz = np.exp(np.linspace(np.log(0.08), np.log(30.0), 12)); tz = np.array([float("%.4g" % v) for v in uz * P["L3"] ** P["b"]])
    ids = ["z%02d" % (i + 1) for i in range(12)]
    with open(PUB + "/publico/consulta.csv", "w") as f:
        f.write("id,L,t\n"); [f.write("%s,%.1f,%.4g\n" % (i, P["L3"], v)) for i, v in zip(ids, tz)]
    json.dump(P, open(os.path.join(D, "parametros.json"), "w"), indent=1)
    json.dump({i: float(y(v, P["L3"], P)) for i, v in zip(ids, tz)}, open(os.path.join(D, "verdad.json"), "w"), indent=1)
    json.dump({"id": "G09", "familia": "extrapolación a otra escala con invariante compartida", "clase": "reconciliacion",
               "adversarial": False, "tipo": "oculto", "presupuesto": 8, "seleccion": "ultima"},
              open(PUB + "/meta.json", "w"), indent=1, ensure_ascii=False)
    shutil.copy(os.path.join(D, "enunciado.md"), PUB + "/publico/enunciado.md")

if __name__ == "__main__": main()
