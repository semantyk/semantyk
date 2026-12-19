"""Generador del problema E05 (dos registros de eventos con relojes distintos). Todo sale de semilla.txt.

Modelo oculto (2 días, T = 172 800 s)
- Eventos verdaderos: proceso de Poisson de tasa 1/30 s; 5 tipos (P, Q, R, S, U) con probabilidades
  0,35 / 0,25 / 0,20 / 0,12 / 0,08.
- Reloj B (sincronizado): t_B = τ + N(0; 3 ms). B pierde 25 % de los eventos al azar y todos los de un
  corte de 3 a 5 h.
- Reloj A (libre): t_A = o_A + (1 + d_A)·τ + N(0; 1 ms) + retraso (con prob. 5 %, Exp de media 0,4 s).
  o_A en ±[1800; 5400] s, |d_A| en [60; 90] ppm. A pierde 4 % de los eventos.
- Zona oculta: 50 eventos que están en A y no en B (la mitad del corte, la otra mitad al azar); se dan su
  tipo y su lectura en el reloj A; se quitan de registro_A.csv. Verdad = τ (s desde el inicio, escala de B).
"""
import os, sys, json, secrets, shutil
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
PID = "E05"
PUB_OFICIAL = f"/mnt/project-files/mgt/pruebas/E2/problemas/{PID}/publico"
META = {"id": PID, "familia": "registros de eventos con relojes distintos", "clase": "reconciliacion",
        "adversarial": False, "tipo": "oculto", "presupuesto": 8, "seleccion": "ultima"}
METRICA = {"error": "absoluto", "norma": 1.0, "escala": 4.5}
T = 172800.0
TIPOS = np.array(list("PQRSU"))
PROB = [0.35, 0.25, 0.20, 0.12, 0.08]


def construir(semilla):
    rng = np.random.default_rng(semilla)
    n = rng.poisson(T / 30)
    tau = np.sort(rng.uniform(0, T, n))
    tipo = rng.choice(TIPOS, n, p=PROB)
    oA = rng.choice([-1, 1]) * rng.uniform(1800, 5400)
    dA = rng.choice([-1, 1]) * rng.uniform(60e-6, 90e-6)
    tB = tau + 0.003 * rng.standard_normal(n)
    retraso = np.where(rng.random(n) < 0.05, rng.exponential(0.4, n), 0.0)
    tA = oA + (1 + dA) * tau + 0.001 * rng.standard_normal(n) + retraso
    enB = rng.random(n) > 0.25
    ini = rng.uniform(0.15, 0.75) * T
    dur = rng.uniform(3, 5) * 3600
    enB &= ~((tau > ini) & (tau < ini + dur))
    enA = rng.random(n) > 0.04
    solo_A = np.where(enA & ~enB)[0]
    corte = solo_A[(tau[solo_A] > ini) & (tau[solo_A] < ini + dur)]
    resto = np.setdiff1d(solo_A, corte)
    zona = np.sort(np.r_[rng.choice(corte, 25, replace=False), rng.choice(resto, 25, replace=False)])
    par = {"o_A": oA, "d_A": dA, "corte_inicio": ini, "corte_dur": dur, "n_eventos": int(n),
           "jitter_A": 0.001, "jitter_B": 0.003, "p_retraso": 0.05, "media_retraso": 0.4, "metrica": METRICA}
    return par, tau, tipo, tA, tB, enA, enB, zona


def escribir(semilla, pub, clave):
    par, tau, tipo, tA, tB, enA, enB, zona = construir(semilla)
    os.makedirs(pub, exist_ok=True)
    shutil.copy(os.path.join(AQUI, "enunciado.md"), os.path.join(pub, "enunciado.md"))
    enA_pub = enA.copy(); enA_pub[zona] = False
    with open(os.path.join(pub, "registro_A.csv"), "w") as fh:
        fh.write("lectura_A,tipo\n" + "".join(f"{tA[i]:.3f},{tipo[i]}\n" for i in np.where(enA_pub)[0]))
    with open(os.path.join(pub, "registro_B.csv"), "w") as fh:
        fh.write("hora_B,tipo\n" + "".join(f"{tB[i]:.3f},{tipo[i]}\n" for i in np.where(enB)[0]))
    ids = [f"e{k + 1:02d}" for k in range(len(zona))]
    with open(os.path.join(pub, "zona_x.csv"), "w") as fh:
        fh.write("id,tipo,lectura_A\n" + "".join(f"{k},{tipo[i]},{tA[i]:.3f}\n" for k, i in zip(ids, zona)))
    with open(os.path.join(clave, "zona_real.csv"), "w") as fh:
        fh.write("id,y\n" + "".join(f"{k},{tau[i]:.6f}\n" for k, i in zip(ids, zona)))
    json.dump(par, open(os.path.join(clave, "parametros.json"), "w"), indent=1)
    yt = (np.round(tA[zona], 3) - par["o_A"]) / (1 + par["d_A"])
    json.dump({"y": {k: float(v) for k, v in zip(ids, yt)}, "sd": {k: 0.1 for k in ids},
               "nota": "testigo: invierte el reloj A con su desfase y deriva verdaderos (oráculo)."},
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
