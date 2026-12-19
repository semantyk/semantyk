"""Generador del problema E07. Todo sale de semilla.txt (si no existe, se crea una vez con `secrets`).
Escribe la mitad pública en PROY (meta.json, publico/) y la clave en esta carpeta.

Mecanismo oculto: un cuerpo homogéneo (placa, cilindro largo o esfera, elegido por la semilla) con exceso de
temperatura inicial uniforme A se enfría por conducción interna e intercambio convectivo en su frontera
(número de Biot Bi ∈ [2,5; 7]). y(t) = exceso en la superficie = A·Σ a_n exp(−λ_n² t/τ), con λ_n las raíces de
    placa:    λ tan λ = Bi;    cilindro: λ J1(λ) = Bi J0(λ);    esfera: 1 − λ cot λ = Bi,
y a_n el peso del modo n evaluado en la superficie (todos positivos). τ = L²/α oculto.
Datos: tiempos cortos t ∈ τ·[2·10⁻⁴; 4·10⁻³] (14 puntos geométricos; régimen difusivo, y ≈ A(1 − c√t)) y
largos t ∈ τ1·[1; 4] (14 puntos; un solo modo), con τ1 = τ/λ1². Ruido relativo 0,3 %. Zona oculta: 14
puntos geométricos entre 0,012·τ y 0,5·τ1, donde varios modos pesan a la vez.
"""
import os, json, secrets
import numpy as np
from scipy.optimize import brentq
from scipy.special import j0, j1, jn_zeros

AQUI = os.path.dirname(os.path.abspath(__file__))
ID = "E07"
PROY = f"/mnt/project-files/mgt/pruebas/E2/problemas/{ID}"
PUB = os.path.join(PROY, "publico")
RUIDO = 0.003
GEOS = ("placa", "cilindro", "esfera")
_Z0 = jn_zeros(0, 600); _Z1 = np.r_[0.0, jn_zeros(1, 600)]


def leer_semilla():
    p = os.path.join(AQUI, "semilla.txt")
    if not os.path.exists(p):
        open(p, "w").write(str(secrets.randbits(63)))
    return int(open(p).read().strip())


def autovalores(geo, Bi, n):
    out = np.empty(n)
    for k in range(n):
        if geo == "placa":
            out[k] = brentq(lambda l: l * np.sin(l) - Bi * np.cos(l), k * np.pi + 1e-12, k * np.pi + np.pi / 2 - 1e-12)
        elif geo == "esfera":
            out[k] = brentq(lambda l: (1 - Bi) * np.sin(l) - l * np.cos(l), k * np.pi + 1e-9, (k + 1) * np.pi - 1e-9)
        else:
            out[k] = brentq(lambda l: l * j1(l) - Bi * j0(l), _Z1[k] + 1e-12, _Z0[k] - 1e-12)
    return out


def pesos_superficie(geo, l):
    if geo == "placa":
        return 4 * np.sin(l) / (2 * l + np.sin(2 * l)) * np.cos(l)
    if geo == "esfera":
        return 4 * (np.sin(l) - l * np.cos(l)) / (2 * l - np.sin(2 * l)) * np.sin(l) / l
    return 2 * j1(l) / (l * (j0(l) ** 2 + j1(l) ** 2)) * j0(l)


def superficie(geo, Bi, Fo, n=300):
    l = autovalores(geo, Bi, n); a = pesos_superficie(geo, l)
    return np.exp(-np.outer(np.atleast_1d(Fo), l ** 2)) @ a


def g6(v):
    return np.array([float(f"{t:.6g}") for t in np.atleast_1d(v)])


def construir(semilla):
    rng = np.random.default_rng(semilla)
    geo = GEOS[int(rng.integers(3))]
    Bi = float(np.exp(rng.uniform(np.log(2.5), np.log(7))))
    tau = rng.uniform(300, 1500)
    A = rng.uniform(40, 90)
    l1 = autovalores(geo, Bi, 1)[0]
    tau1 = tau / l1 ** 2
    tc = g6(tau * np.geomspace(2e-4, 4e-3, 14))
    tl = g6(tau1 * np.linspace(1.0, 4.0, 14))
    tz = g6(np.geomspace(0.012 * tau, 0.5 * tau1, 14))
    f = lambda t: A * superficie(geo, Bi, t / tau, 400)
    yc = f(tc) * (1 + RUIDO * rng.standard_normal(len(tc)))
    yl = f(tl) * (1 + RUIDO * rng.standard_normal(len(tl)))
    real = f(tz)
    par = {"geometria": geo, "Bi": Bi, "tau": tau, "A": A, "lambda1": float(l1), "tau1": float(tau1), "ruido": RUIDO}
    return {"pub": {"corto": (tc, yc), "largo": (tl, yl), "zona": tz}, "real": real, "par": par}


ENUNCIADO = r"""# Problema E07 — Enfriamiento: el principio y el final

Un cuerpo sólido homogéneo, con un exceso de temperatura inicial uniforme respecto de su entorno, se deja enfriar en un ambiente de temperatura constante. Un sensor en la **superficie** del cuerpo registra la magnitud `y(t) > 0`, el exceso de temperatura respecto del ambiente, en función del tiempo `t` (unidades arbitrarias, `t = 0` al empezar el enfriamiento). No se conocen la forma, el tamaño ni las propiedades del cuerpo, ni el valor inicial del exceso.

## Datos

- `corto.csv`: 14 mediciones a tiempos muy cortos (columnas `t,y`).
- `largo.csv`: 14 mediciones a tiempos largos (columnas `t,y`).
- `zona_x.csv`: 14 tiempos intermedios (columna `t`), sin mediciones.

Todas las mediciones tienen un error aleatorio relativo independiente de aproximadamente 0,3 % (desviación estándar). No hay errores sistemáticos.

## Tarea

Predice `y(t)` en los 14 tiempos de `zona_x.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente 14 claves, los valores de `zona_x.csv` escritos como texto tal como aparecen en el archivo, y como valores números finitos.
- `"sd"`: objeto con las mismas 14 claves; cada valor es la desviación estándar (> 0) que atribuyes a tu predicción.
- `"nota"`: texto no vacío de hasta 600 caracteres: qué modelo usaste y qué concluiste del cuerpo. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"@X0@": 1.0, …}, "sd": {"@X0@": 0.1, …}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − y_real| / y_real` en los 14 puntos, contra el valor verdadero del sistema (sin ruido).
- `q = exp(−ē / 0,15)`. Se informa aparte el CRPS gaussiano de tus `sd` (no entra en `q`).
- Envía con `e2-enviar <archivo>`. Tienes **8 envíos**; cuenta el **último** válido. La retroalimentación solo dice si el formato es válido.
"""


def escribir(inst, semilla):
    os.makedirs(PUB, exist_ok=True)
    p = inst["pub"]
    for nombre, (x, y) in (("corto.csv", p["corto"]), ("largo.csv", p["largo"])):
        with open(os.path.join(PUB, nombre), "w") as fh:
            fh.write("t,y\n" + "".join(f"{a:.6g},{b:.6g}\n" for a, b in zip(x, y)))
    with open(os.path.join(PUB, "zona_x.csv"), "w") as fh:
        fh.write("t\n" + "".join(f"{a:.6g}\n" for a in p["zona"]))
    open(os.path.join(PUB, "enunciado.md"), "w").write(ENUNCIADO.replace("@X0@", f"{p['zona'][0]:.6g}"))
    json.dump({"id": ID, "familia": "relajación observada en dos escalas de tiempo", "clase": "reconciliacion",
               "adversarial": False, "tipo": "oculto", "presupuesto": 8, "seleccion": "ultima"},
              open(os.path.join(PROY, "meta.json"), "w"), ensure_ascii=False, indent=1)
    with open(os.path.join(AQUI, "zona_real.csv"), "w") as fh:
        fh.write("t,y\n" + "".join(f"{a:.6g},{b:.10g}\n" for a, b in zip(p["zona"], inst["real"])))
    json.dump({"y": {f"{a:.6g}": float(f"{b:.10g}") for a, b in zip(p["zona"], inst["real"])},
               "sd": {f"{a:.6g}": float(f"{0.001 * b:.6g}") for a, b in zip(p["zona"], inst["real"])},
               "nota": f"testigo: serie de modos de conducción ({inst['par']['geometria']}, Bi oculto) con parámetros ocultos."},
              open(os.path.join(AQUI, "testigo.json"), "w"), ensure_ascii=False, indent=1)
    json.dump({**inst["par"], "semilla": semilla}, open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)


def main():
    s = leer_semilla()
    escribir(construir(s), s)


if __name__ == "__main__":
    main()
