"""Generador del problema M05 (se ejecuta una sola vez). Elige los parámetros ocultos con `secrets`,
escribe los datos públicos en ../publico/ y la clave (parámetros, verdad, testigo) en esta carpeta.

Modelo oculto: perfil de intensidad de una rendija de ancho `a` iluminada por una onda plana de
longitud de onda `lam`, en una pantalla a distancia p, en aproximación paraxial (integrales de Fresnel):
    y(x; p) = ½ [ (C(v2) − C(v1))² + (S(v2) − S(v1))² ],  v1,2 = √(2/(lam·p)) · (∓a/2 − x).
Número de Fresnel (semiancho): N = (a/2)² / (lam·p). Régimen bajo de p: N grande; alto: N ≪ 1; zona: N ~ 1.
"""
import os, json, secrets
import numpy as np
from scipy.special import fresnel

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(AQUI, "..", "publico")

N_BAJO = [100, 50, 30, 20]            # p pequeño (N grande)
N_ALTO = [0.05, 0.035, 0.025, 0.015]  # p grande (N ≪ 1)
N_ZONA = [2.5, 1.8, 1.3, 0.95, 0.7]   # zona oculta (N ~ 1)
PUNTOS = 121
RUIDO_REL, RUIDO_PISO = 0.01, 0.003


def perfil(x, p, a, lam):
    k = np.sqrt(2.0 / (lam * p))
    s1, c1 = fresnel(k * (-a / 2 - x))
    s2, c2 = fresnel(k * (a / 2 - x))
    return 0.5 * ((c2 - c1) ** 2 + (s2 - s1) ** 2)


def sig(v, n=3):
    return float(f"{v:.{n}g}")


def rejilla(p, a, lam):
    # ventana que abarca el patrón visible (crece linealmente con p); 2 cifras
    w = sig(0.6 * a + 3.5 * lam * p / a, 2)
    return np.linspace(-w, w, PUNTOS)


def main():
    rnd = secrets.SystemRandom()
    a = round(rnd.uniform(0.5, 1.5), 4)
    lam = round(rnd.uniform(4e-4, 8e-4), 7)
    semilla = secrets.randbits(63)
    rng = np.random.default_rng(semilla)
    a2l = (a / 2) ** 2 / lam

    def filas(lista_n, ruido):
        out = []
        for n in lista_n:
            p = sig(a2l / n)
            x = rejilla(p, a, lam)
            y = perfil(x, p, a, lam)
            if ruido:
                y = y * (1 + RUIDO_REL * rng.standard_normal(x.size)) + RUIDO_PISO * y.max() * rng.standard_normal(x.size)
            out += [(p, float(f"{xi:.6g}"), yi) for xi, yi in zip(x, y)]
        return out

    os.makedirs(PUB, exist_ok=True)
    for nombre, lista in (("regimen_bajo.csv", N_BAJO), ("regimen_alto.csv", N_ALTO)):
        with open(os.path.join(PUB, nombre), "w") as fh:
            fh.write("p,x,y\n")
            for p, x, y in filas(lista, True):
                fh.write(f"{p:.6g},{x:.6g},{y:.6g}\n")
    zona = filas(N_ZONA, False)
    with open(os.path.join(PUB, "zona_x.csv"), "w") as fh:
        fh.write("p,x\n")
        for p, x, _ in zona:
            fh.write(f"{p:.6g},{x:.6g}\n")
    for nombre in ("zona_real.csv", "testigo.csv"):
        with open(os.path.join(AQUI, nombre), "w") as fh:
            fh.write("p,x,y\n")
            for p, x, _ in zona:
                fh.write(f"{p:.6g},{x:.6g},{perfil(np.array(x), p, a, lam):.10g}\n")
    json.dump({"a": a, "lam": lam, "N_bajo": N_BAJO, "N_alto": N_ALTO, "N_zona": N_ZONA,
               "puntos_por_perfil": PUNTOS, "ruido_rel": RUIDO_REL, "ruido_piso": RUIDO_PISO},
              open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)
    open(os.path.join(AQUI, "semilla.txt"), "w").write(str(semilla))


if __name__ == "__main__":
    main()
