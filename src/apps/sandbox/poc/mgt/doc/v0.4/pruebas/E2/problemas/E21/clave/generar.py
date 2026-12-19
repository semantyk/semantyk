"""Generador del problema E21 (tomografía de juguete). Lee la semilla de semilla.txt (la crea con
`secrets` si no existe), escribe los datos públicos y la clave.

Verdad oculta: imagen binaria N×N con K objetos. Cada objeto es el conjunto de píxeles cuyo centro cae
dentro de un polígono convexo aleatorio; los objetos no se tocan (ni por lado ni por esquina) y cada uno
es 4-conexo. Datos públicos: sumas exactas por filas, columnas y diagonales (i − j constante).
Aceptación de la instancia: la retroproyección umbralizada falla en ≥ 40 % del área y la reconstrucción de
mínimo perímetro con proyecciones exactas (tomo.min_perimetro) recupera la imagen exacta (identificable).
"""
import os, json, secrets
import numpy as np
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tomo

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E21/publico"
N = 28
K = 4


def semilla():
    p = os.path.join(AQUI, "semilla.txt")
    if not os.path.exists(p):
        open(p, "w").write(str(secrets.randbits(63)))
    return int(open(p).read().strip())


def poligono(rng):
    r = rng.uniform(3.2, 6.5)
    nv = rng.integers(4, 8)
    ang = np.sort(rng.uniform(0, 2 * np.pi, nv))
    rad = r * rng.uniform(0.7, 1.15, nv)
    ex = rng.uniform(0.6, 1.0)  # alargamiento
    rot = rng.uniform(0, np.pi)
    px, py = rad * np.cos(ang), ex * rad * np.sin(ang)
    c, s = np.cos(rot), np.sin(rot)
    P = np.c_[c * px - s * py, s * px + c * py]
    from scipy.spatial import ConvexHull
    h = ConvexHull(P)
    return P[h.vertices], r


def rasterizar(V, cx, cy):
    ii, jj = np.mgrid[0:N, 0:N]
    X, Y = ii + 0.5 - cx, jj + 0.5 - cy
    dentro = np.ones((N, N), bool)
    n = len(V)
    for k in range(n):
        a, b = V[k], V[(k + 1) % n]
        cr = (b[0] - a[0]) * (Y - a[1]) - (b[1] - a[1]) * (X - a[0])
        dentro &= cr >= 0  # hull en sentido antihorario
    return dentro


def conexo4(M):
    from scipy.ndimage import label
    _, n = label(M)
    return n == 1


def dilatar8(M):
    from scipy.ndimage import binary_dilation
    return binary_dilation(M, structure=np.ones((3, 3), bool))


def proyecciones(img):
    filas = img.sum(1)
    cols = img.sum(0)
    diag = np.array([np.trace(img, offset=-k) for k in range(-(N - 1), N)])  # k = i - j
    return filas, cols, diag


def main():
    rng = np.random.default_rng(semilla())
    while True:
        img = np.zeros((N, N), bool)
        objs = []
        ok = True
        for _ in range(K):
            for _t in range(500):
                V, r = poligono(rng)
                cx, cy = rng.uniform(r * 0.8, N - r * 0.8, 2)
                M = rasterizar(V, cx, cy)
                if M.sum() < 12 or not conexo4(M):
                    continue
                if (dilatar8(M) & img).any():
                    continue
                img |= M
                objs.append({"vertices": (V + [cx, cy]).round(4).tolist(), "pixeles": int(M.sum())})
                break
            else:
                ok = False
        frac = img.mean()
        if not (ok and 0.20 <= frac <= 0.38):
            continue
        meds = tomo.proyectar(img)
        e_bp = (tomo.retroproyeccion(meds, N) != img).sum() / img.sum()
        if e_bp < 0.40:  # demasiado fácil para una retroproyección
            continue
        rec = tomo.min_perimetro(meds, N, limite=60)
        if rec is not None and (rec == img).all():  # identificable con la regla declarada
            break
    f, c, d = proyecciones(img.astype(int))
    os.makedirs(PUB, exist_ok=True)
    with open(os.path.join(PUB, "filas.csv"), "w") as fh:
        fh.write("i,suma\n" + "".join(f"{i},{v}\n" for i, v in enumerate(f)))
    with open(os.path.join(PUB, "columnas.csv"), "w") as fh:
        fh.write("j,suma\n" + "".join(f"{j},{v}\n" for j, v in enumerate(c)))
    with open(os.path.join(PUB, "diagonales.csv"), "w") as fh:
        fh.write("k,suma\n" + "".join(f"{k},{v}\n" for k, v in zip(range(-(N - 1), N), d)))
    filas_txt = ["".join("1" if x else "0" for x in fila) for fila in img]
    open(os.path.join(AQUI, "imagen_real.txt"), "w").write("\n".join(filas_txt) + "\n")
    json.dump({"imagen": filas_txt, "nota": "testigo: imagen verdadera"},
              open(os.path.join(AQUI, "testigo.json"), "w"), indent=1)
    json.dump({"N": N, "K": K, "pixeles_totales": int(img.sum()), "objetos": objs},
              open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
