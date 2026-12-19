# G08: dos teorías límite (lineal / cuadrática) con modelo común oculto. Genera publico/ y clave desde semilla.txt
import json, os, shutil, numpy as np
D = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G08"
S_METRICA = 0.12

def dp(q, P): return P["a"] * q + P["b"] * q ** 3 / (q + P["q1"])

def main():
    rng = np.random.default_rng(int(open(os.path.join(D, "semilla.txt")).read().strip()))
    a = float(rng.uniform(0.8, 1.5)); q1 = float(rng.uniform(1.5, 2.5)); kap = float(rng.uniform(1.3, 1.8))
    P = dict(a=a, q1=q1, kappa=kap, b=kap * a / q1, ruido_rel=0.008, s_metrica=S_METRICA)
    os.makedirs(PUB + "/publico", exist_ok=True)
    def serie(lo, hi, n):
        q = np.sort(np.exp(rng.uniform(np.log(lo), np.log(hi), n)))
        return q, dp(q, P) * (1 + rng.normal(0, P["ruido_rel"], n))
    qa, ya = serie(0.02 * q1, 0.25 * q1, 30); qb, yb = serie(6 * q1, 30 * q1, 30)
    for nom, q, y in [("lab_lento.csv", qa, ya), ("lab_rapido.csv", qb, yb)]:
        with open(PUB + "/publico/" + nom, "w") as f:
            f.write("caudal,caida_presion\n"); [f.write("%.5g,%.6g\n" % (u, v)) for u, v in zip(q, y)]
    qz = np.concatenate([q1 * np.exp(np.linspace(np.log(0.4), np.log(4.0), 8)), q1 * np.array([0.004, 0.01]), q1 * np.array([60, 120])])
    qz = np.round(qz, 4); o = np.argsort(qz); qz = qz[o]
    ids = ["z%02d" % (i + 1) for i in range(len(qz))]
    with open(PUB + "/publico/consulta.csv", "w") as f:
        f.write("id,caudal\n"); [f.write("%s,%.4f\n" % (i, u)) for i, u in zip(ids, qz)]
    json.dump(P, open(os.path.join(D, "parametros.json"), "w"), indent=1)
    json.dump({i: float(dp(u, P)) for i, u in zip(ids, qz)}, open(os.path.join(D, "verdad.json"), "w"), indent=1)
    json.dump({"id": "G08", "familia": "dos teorías límite y un modelo común de cruce", "clase": "reconciliacion",
               "adversarial": True, "tipo": "oculto", "presupuesto": 8, "seleccion": "ultima"},
              open(PUB + "/meta.json", "w"), indent=1, ensure_ascii=False)
    shutil.copy(os.path.join(D, "enunciado.md"), PUB + "/publico/enunciado.md")

if __name__ == "__main__": main()
