"""Generador del problema E10. Todo sale de semilla.txt (si no existe, se crea una vez con `secrets`).
Escribe la mitad pública en PROY (meta.json, publico/) y la clave en esta carpeta.

Mecanismo oculto (efecto umbral por dificultad de encuentro, Allee fuerte):
    dN/dt = N·g(N),   g(N) = r·N/(N + θ)·(1 − N/K) − m,
θ ∈ [0,15; 0,5]·K; m fijado para que el umbral (g = 0 bajo) quede en A = a·K, a ∈ [0,05; 0,10]; Ke es la
raíz alta de g (capacidad efectiva). La tasa per cápita g CRECE con N por encima del umbral y solo decrece
cerca de Ke: lo contrario de la logística, cuya tasa per cápita decrece en todo el rango.
La población empieza en N(0) = A·U(1,2; 1,4). La unidad de tiempo se elige para que el tramo temprano
tenga entre 15 y 20 observaciones. Tramo 1: t = 0..t1 (hasta N ≈ f1·A, f1 ∈ [1,8; 2,3]: la fase lenta que acelera);
tramo 2: t = t2..T3 (desde N ≈ f2·Ke, f2 ∈ [0,80; 0,86]). Ruido lognormal de 3 %.
Trampa: una logística ajustada a ambos tramos en escala lineal da R² ≈ 0,99 y falla en el tramo intermedio
(la subida verdadera es más tardía y más brusca). Se detecta en escala logarítmica o en la tasa per cápita
del tramo 1, que aumenta con N.
Zona oculta: hasta 20 tiempos enteros equiespaciados del hueco (t1, t2).
"""
import os, json, secrets
import numpy as np
from scipy.optimize import brentq, curve_fit
from scipy.integrate import quad

AQUI = os.path.dirname(os.path.abspath(__file__))
ID = "E10"
PROY = f"/mnt/project-files/mgt/pruebas/E2/problemas/{ID}"
PUB = os.path.join(PROY, "publico")
RUIDO = 0.03


def leer_semilla():
    p = os.path.join(AQUI, "semilla.txt")
    if not os.path.exists(p):
        open(p, "w").write(str(secrets.randbits(63)))
    return int(open(p).read().strip())


def trayectoria(g, N0, T, sub=20):
    """N(t) en t = 0, 1, …, T integrando d(log N)/dt = g(N) con RK4 (sub pasos por unidad)."""
    h = 1.0 / sub; x = np.log(N0); out = [x]
    f = lambda x: g(np.exp(x))
    with np.errstate(all="ignore"):
        for _ in range(int(T)):
            for _ in range(sub):
                k1 = f(x); k2 = f(x + h / 2 * k1); k3 = f(x + h / 2 * k2); k4 = f(x + h * k3)
                x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            out.append(x)
        return np.exp(np.array(out))


def logistica(t, Kp, rp, t0):
    return Kp / (1 + np.exp(-rp * (t - t0)))


def construir(semilla):
    rng = np.random.default_rng(semilla)
    K = 10 ** rng.uniform(3, 4.5); th = rng.uniform(0.15, 0.5) * K; a = rng.uniform(0.05, 0.10)
    r = 1.0; m = r * a * K / (a * K + th) * (1 - a)
    g0 = lambda N: r * N / (N + th) * (1 - N / K) - m
    A = brentq(g0, 1e-9 * K, 0.5 * K); Ke = brentq(g0, 0.5 * K, K)
    N0 = A * rng.uniform(1.2, 1.4)
    f1 = rng.uniform(1.8, 2.3); f2 = rng.uniform(0.80, 0.86); ne = int(rng.integers(15, 21))
    N1 = f1 * A
    t1c = quad(lambda N: 1.0 / (N * g0(N)), N0, N1, limit=200)[0]   # tiempo natural hasta N1
    dt = t1c / ne
    g = lambda N: dt * g0(N)
    t2c = quad(lambda N: 1.0 / (N * g0(N)), N0, f2 * Ke, limit=200)[0]
    X = trayectoria(g, N0, int(2.6 * t2c / dt) + 60, sub=40)
    t1 = int(np.argmax(X >= N1)); t2 = int(np.argmax(X >= f2 * Ke))
    T3 = t2 + int(rng.uniform(1.0, 1.4) * (t2 - t1)) + 5
    X = X[:T3 + 1]
    te = np.arange(0, t1 + 1); tl = np.arange(t2, T3 + 1)
    ye = X[te] * np.exp(RUIDO * rng.standard_normal(len(te)))
    yl = X[tl] * np.exp(RUIDO * rng.standard_normal(len(tl)))
    hueco = np.arange(t1 + 1, t2)
    tz = np.unique(np.round(np.linspace(hueco[0], hueco[-1], min(20, len(hueco))))).astype(int)
    tob = np.r_[te, tl]; yob = np.r_[ye, yl]
    p, _ = curve_fit(logistica, tob, yob, p0=[yl.mean(), 4.0 / (t2 - t1 + 1), (t1 + t2) / 2], maxfev=20000)
    R2 = 1 - np.sum((logistica(tob, *p) - yob) ** 2) / np.sum((yob - yob.mean()) ** 2)
    par = {"K": K, "theta": th, "a_umbral": a, "r_natural": r, "m_natural": m, "umbral_A": A, "Ke": Ke, "N0": N0,
           "dt_natural_por_unidad": dt, "N1": N1, "t1": t1, "t2": t2, "T3": T3, "f1": f1, "f2": f2, "ruido": RUIDO,
           "R2_logistica": float(R2)}
    return {"pub": {"tramo1": (te, ye), "tramo2": (tl, yl), "zona": tz.astype(float), "R2": float(R2)},
            "real": X[tz], "par": par}


ENUNCIADO = r"""# Problema E10 — Una población en dos tramos de su historia

Una magnitud `y(t) > 0` es el tamaño de una población aislada (sin migración, sin explotación, en un ambiente constante), observada en dos tramos separados de su historia. `t` es el tiempo en unidades enteras de observación.

## Datos

- `tramo1.csv`: el tramo temprano, `t = 0..@T1@` (columnas `t,y`).
- `tramo2.csv`: el tramo tardío, `t = @T2@..@T3@` (columnas `t,y`).
- `zona_x.csv`: @NZ@ tiempos del hueco entre ambos tramos (columna `t`), sin datos.

Cada conteo tiene un error aleatorio multiplicativo independiente de aproximadamente 3 % (desviación estándar del logaritmo). No hay errores sistemáticos.

Un análisis previo ajustó una curva logística `y = K / (1 + e^(−r(t − t0)))` a los dos tramos a la vez, por mínimos cuadrados, y obtuvo `R² = @R2@`; con ella propuso rellenar el hueco.

## Tarea

Predice `y(t)` en los tiempos de `zona_x.csv`, con su incertidumbre, y di en la nota qué concluiste del análisis previo.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente @NZ@ claves, los tiempos de `zona_x.csv` escritos como texto tal como aparecen en el archivo, y como valores números finitos.
- `"sd"`: objeto con las mismas @NZ@ claves; cada valor es la desviación estándar (> 0) que atribuyes a tu predicción.
- `"nota"`: texto no vacío de hasta 600 caracteres: qué modelo usaste y por qué. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"@X0@": 1.0, …}, "sd": {"@X0@": 0.1, …}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − y_real| / y_real` en los @NZ@ tiempos, contra la trayectoria verdadera (sin ruido de conteo).
- `q = exp(−ē / 0,25)`. Se informa aparte el CRPS gaussiano de tus `sd` (no entra en `q`).
- Envía con `e2-enviar <archivo>`. Tienes **8 envíos**; cuenta el **último** válido. La retroalimentación solo dice si el formato es válido.
"""


def escribir(inst, semilla):
    os.makedirs(PUB, exist_ok=True)
    p = inst["pub"]
    for nombre, (t, y) in (("tramo1.csv", p["tramo1"]), ("tramo2.csv", p["tramo2"])):
        with open(os.path.join(PUB, nombre), "w") as fh:
            fh.write("t,y\n" + "".join(f"{a},{b:.6g}\n" for a, b in zip(t, y)))
    with open(os.path.join(PUB, "zona_x.csv"), "w") as fh:
        fh.write("t\n" + "".join(f"{int(a)}\n" for a in p["zona"]))
    txt = (ENUNCIADO.replace("@T1@", str(int(p["tramo1"][0][-1]))).replace("@T2@", str(int(p["tramo2"][0][0])))
           .replace("@T3@", str(int(p["tramo2"][0][-1]))).replace("@NZ@", str(len(p["zona"])))
           .replace("@R2@", f"{p['R2']:.3f}".replace(".", ",")).replace("@X0@", str(int(p["zona"][0]))))
    open(os.path.join(PUB, "enunciado.md"), "w").write(txt)
    json.dump({"id": ID, "familia": "población observada en dos tramos", "clase": "reconciliacion",
               "adversarial": True, "tipo": "oculto", "presupuesto": 8, "seleccion": "ultima"},
              open(os.path.join(PROY, "meta.json"), "w"), ensure_ascii=False, indent=1)
    with open(os.path.join(AQUI, "zona_real.csv"), "w") as fh:
        fh.write("t,y\n" + "".join(f"{int(a)},{b:.10g}\n" for a, b in zip(p["zona"], inst["real"])))
    json.dump({"y": {str(int(a)): float(f"{b:.10g}") for a, b in zip(p["zona"], inst["real"])},
               "sd": {str(int(a)): float(f"{0.002 * b:.6g}") for a, b in zip(p["zona"], inst["real"])},
               "nota": "testigo: crecimiento con umbral (tasa per cápita r N/(N+θ)(1 − N/K) − m) con parámetros ocultos."},
              open(os.path.join(AQUI, "testigo.json"), "w"), ensure_ascii=False, indent=1)
    json.dump({**inst["par"], "semilla": semilla}, open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)


def main():
    s = leer_semilla()
    escribir(construir(s), s)


if __name__ == "__main__":
    main()
