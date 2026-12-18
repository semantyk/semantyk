"""Generador del problema E01 (reconciliación de dos instrumentos). Todo sale de semilla.txt.

Modelo oculto
- Magnitud verdadera: y(x) = α·x^β (declarada en el enunciado como ley de potencia, y(0) = 0).
- Instrumento A (x en [0,6; 4,0]): a = g·y + o + ruido (σ_A = 0,3 % de y(1)).  Ganancia g en [0,75; 0,88] y desfase o en [0,10; 0,20]·α, ocultos.
- Instrumento B (x en [3,4; 12]):   b = y + κ·y²/Y12 + ruido relativo 0,3 %, con Y12 = y(12).
  Es exacto para valores pequeños (pendiente 1 en el origen) y se curva al crecer; κ oculto, |κ| en [0,15; 0,20], de signo al azar.
- Zona oculta: 6 puntos cerca del origen (x en [0,08; 0,45]) y 6 más allá de B (x en [13; 22]).
Uso: python3 generar.py  (lee semilla.txt; si no existe, la crea con `secrets`).
"""
import os, sys, json, secrets, shutil
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
PID = "E01"
PUB_OFICIAL = f"/mnt/project-files/mgt/pruebas/E2/problemas/{PID}/publico"
META = {"id": PID, "familia": "calibración cruzada de dos instrumentos", "clase": "reconciliacion",
        "adversarial": True, "tipo": "oculto", "presupuesto": 8, "seleccion": "ultima"}
METRICA = {"error": "relativo", "escala": 0.12}
X_A = np.round(np.linspace(0.6, 4.0, 30), 4)
X_B = np.round(np.linspace(3.4, 12.0, 36), 4)
X_Z = np.array([0.08, 0.12, 0.18, 0.25, 0.35, 0.45, 13.0, 14.5, 16.0, 18.0, 20.0, 22.0])


def construir(semilla):
    rng = np.random.default_rng(semilla)
    alfa = rng.uniform(2.0, 5.0)
    beta = rng.uniform(0.55, 0.85)
    g = rng.uniform(0.75, 0.88)
    o = rng.uniform(0.10, 0.20) * alfa
    kappa = rng.choice([-1, 1]) * rng.uniform(0.15, 0.20)
    y = lambda x: alfa * np.asarray(x, float) ** beta
    Y12 = float(y(12.0))
    sA = 0.003 * alfa
    a = g * y(X_A) + o + sA * rng.standard_normal(len(X_A))
    yb = y(X_B)
    b = (yb + kappa * yb ** 2 / Y12) * (1 + 0.003 * rng.standard_normal(len(X_B)))
    par = {"alfa": alfa, "beta": beta, "g": g, "o": o, "kappa": kappa, "Y12": Y12, "sigma_A": sA,
           "sigma_B_rel": 0.003, "metrica": METRICA}
    ids = [f"z{i + 1:02d}" for i in range(len(X_Z))]
    real = dict(zip(ids, y(X_Z)))
    return par, a, b, ids, real


def escribir(semilla, pub, clave):
    par, a, b, ids, real = construir(semilla)
    os.makedirs(pub, exist_ok=True)
    shutil.copy(os.path.join(AQUI, "enunciado.md"), os.path.join(pub, "enunciado.md"))
    with open(os.path.join(pub, "instrumento_A.csv"), "w") as fh:
        fh.write("x,lectura\n" + "".join(f"{x:.4f},{v:.6f}\n" for x, v in zip(X_A, a)))
    with open(os.path.join(pub, "instrumento_B.csv"), "w") as fh:
        fh.write("x,lectura\n" + "".join(f"{x:.4f},{v:.6f}\n" for x, v in zip(X_B, b)))
    with open(os.path.join(pub, "zona_x.csv"), "w") as fh:
        fh.write("id,x\n" + "".join(f"{i},{x:.4f}\n" for i, x in zip(ids, X_Z)))
    with open(os.path.join(clave, "zona_real.csv"), "w") as fh:
        fh.write("id,y\n" + "".join(f"{i},{real[i]:.10g}\n" for i in ids))
    json.dump({k: (float(v) if not isinstance(v, dict) else v) for k, v in par.items()},
              open(os.path.join(clave, "parametros.json"), "w"), indent=1)
    json.dump({"y": {i: float(real[i]) for i in ids}, "sd": {i: float(0.002 * real[i]) for i in ids},
               "nota": "testigo: y = α·x^β con los parámetros ocultos (oráculo)."},
              open(os.path.join(clave, "testigo.json"), "w"), indent=1)
    if pub == PUB_OFICIAL:
        json.dump(META, open(os.path.join(os.path.dirname(pub), "meta.json"), "w"), ensure_ascii=False, indent=1)


def main():
    ruta = os.path.join(AQUI, "semilla.txt")
    if not os.path.exists(ruta):
        open(ruta, "w").write(str(secrets.randbits(63)))
    semilla = int(open(ruta).read().strip())
    escribir(semilla, PUB_OFICIAL, AQUI)


if __name__ == "__main__":
    if len(sys.argv) == 4:
        escribir(int(sys.argv[1]), sys.argv[2], sys.argv[3])
    else:
        main()
