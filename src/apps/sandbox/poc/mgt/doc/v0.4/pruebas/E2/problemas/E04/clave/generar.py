"""Generador del problema E04 (dos métodos para un trazador: saturación oculta y ruido a bajas).

Modelo oculto
- Método M (fluorescencia): m = V·c/(K + c)·(1 + 0,4 %·ε)  — saturación tipo Michaelis–Menten oculta;
  K en [40; 80] µg/L, V en [0,8; 1,6] (unidades de señal).
- Método N (gravimétrico): n = c + σ_N·ε, σ_N = 0,12·K (ruido aditivo grande, sin sesgo).
- Patrones: 8 concentraciones conocidas entre 0,02·K y 0,4·K, cada una medida 2 veces por ambos métodos.
- Muestras de campo emparejadas: 250, c log-uniforme en [0,05·K; 25·K], con ambas lecturas.
- Zona oculta: 40 muestras con ambas lecturas, c log-uniforme en [0,08·K; 20·K]. Verdad = c.
"""
import os, sys, json, secrets, shutil
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
PID = "E04"
PUB_OFICIAL = f"/mnt/project-files/mgt/pruebas/E2/problemas/{PID}/publico"
META = {"id": PID, "familia": "dos métodos analíticos: saturación y ruido", "clase": "reconciliacion",
        "adversarial": True, "tipo": "oculto", "presupuesto": 8, "seleccion": "ultima"}
METRICA = {"error": "relativo", "escala": 0.15}
RM = 0.004


def f_m(c, V, K):
    return V * c / (K + c)


def mle(m, n, V, K, sN, rm=RM):
    """Media posterior de c (y sd) dadas las dos lecturas, con los parámetros dados."""
    grid = np.exp(np.linspace(np.log(K * 1e-3), np.log(K * 200), 6000))
    fm = f_m(grid, V, K)
    ll = -0.5 * ((m[:, None] - fm[None]) / (rm * fm[None])) ** 2 - np.log(fm)[None] - 0.5 * ((n[:, None] - grid[None]) / sN) ** 2
    ll -= ll.max(1, keepdims=True)
    w = np.exp(ll)                       # rejilla log-espaciada: equivale a un prior log-uniforme en c
    mu = (w * grid).sum(1) / w.sum(1)
    sd = np.sqrt((w * (grid - mu[:, None]) ** 2).sum(1) / w.sum(1))
    return mu, sd


def construir(semilla):
    rng = np.random.default_rng(semilla)
    K = rng.uniform(40, 80); V = rng.uniform(0.8, 1.6); sN = 0.12 * K
    fr = np.array([0.02, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4])
    cs = np.round(np.repeat(fr * K, 2), 1)
    ms = f_m(cs, V, K) * (1 + RM * rng.standard_normal(len(cs)))
    ns = cs + sN * rng.standard_normal(len(cs))
    cc = np.exp(rng.uniform(np.log(0.05 * K), np.log(25 * K), 250))
    mc = f_m(cc, V, K) * (1 + RM * rng.standard_normal(250))
    nc = cc + sN * rng.standard_normal(250)
    cz = np.exp(rng.uniform(np.log(0.08 * K), np.log(20 * K), 40))
    mz = f_m(cz, V, K) * (1 + RM * rng.standard_normal(40))
    nz = cz + sN * rng.standard_normal(40)
    par = {"K": K, "V": V, "sigma_N": sN, "ruido_rel_M": RM, "metrica": METRICA}
    return par, (cs, ms, ns), (mc, nc), (cz, mz, nz)


def escribir(semilla, pub, clave):
    par, (cs, ms, ns), (mc, nc), (cz, mz, nz) = construir(semilla)
    os.makedirs(pub, exist_ok=True)
    shutil.copy(os.path.join(AQUI, "enunciado.md"), os.path.join(pub, "enunciado.md"))
    with open(os.path.join(pub, "patrones.csv"), "w") as fh:
        fh.write("c_patron,lectura_M,lectura_N\n" + "".join(f"{c:.1f},{m:.5f},{n:.2f}\n" for c, m, n in zip(cs, ms, ns)))
    with open(os.path.join(pub, "muestras_campo.csv"), "w") as fh:
        fh.write("muestra,lectura_M,lectura_N\n" + "".join(f"c{i + 1:03d},{m:.5f},{n:.2f}\n" for i, (m, n) in enumerate(zip(mc, nc))))
    ids = [f"x{i + 1:02d}" for i in range(len(cz))]
    with open(os.path.join(pub, "zona_x.csv"), "w") as fh:
        fh.write("id,lectura_M,lectura_N\n" + "".join(f"{k},{m:.5f},{n:.2f}\n" for k, m, n in zip(ids, mz, nz)))
    with open(os.path.join(clave, "zona_real.csv"), "w") as fh:
        fh.write("id,y\n" + "".join(f"{k},{c:.6f}\n" for k, c in zip(ids, cz)))
    json.dump(par, open(os.path.join(clave, "parametros.json"), "w"), indent=1)
    mzr = np.round(mz, 5); nzr = np.round(nz, 2)
    mu, sd = mle(mzr, nzr, par["V"], par["K"], par["sigma_N"])
    json.dump({"y": {k: float(v) for k, v in zip(ids, mu)}, "sd": {k: float(v) for k, v in zip(ids, sd)},
               "nota": "testigo: combinación de máxima verosimilitud con la curva M verdadera (Michaelis–Menten) y σ_N verdadera."},
              open(os.path.join(clave, "testigo.json"), "w"), indent=1)
    if pub == PUB_OFICIAL:
        json.dump(META, open(os.path.join(os.path.dirname(pub), "meta.json"), "w"), ensure_ascii=False, indent=1)


def main():
    ruta = os.path.join(AQUI, "semilla.txt")
    if not os.path.exists(ruta):
        open(ruta, "w").write(str(secrets.randbits(63)))
    escribir(int(open(ruta).read().strip()), PUB_OFICIAL, AQUI)


if __name__ == "__main__":
    if len(sys.argv) == 4:
        escribir(int(sys.argv[1]), sys.argv[2], sys.argv[3])
    else:
        main()
