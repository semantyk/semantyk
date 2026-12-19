"""Generador del problema E06. Todo sale de semilla.txt (si no existe, se crea una vez con `secrets`).
Escribe la mitad pública en PROY (meta.json, publico/) y la clave en esta carpeta.

Mecanismo oculto (tipo SIR con una etapa latente, es decir SEIR, mezcla homogénea, población cerrada N):
    S' = −β S I/N,  E' = β S I/N − σ E,  I' = σ E − γ I,  R' = γ I,
con R0 = β/γ ∈ [1,7; 2,8], duración media activa 1/γ ∈ [4; 8] días y latencia media 1/σ ∈ [0,5; 1]·(1/γ);
el brote empieza con E0 ∈ [20; 80] latentes en t = 0. y(t) = I(t) (casos activos).
Datos públicos: días 1..T1 (hasta que se contagió entre 3 % y 6 % de la población): casos activos y nuevos
casos activos de cada día, ambos con ruido Poisson sobre un factor lognormal de 4 %; y el total final de
individuos que llegaron a ser casos activos (ruido 0,5 %). La etapa latente deja una huella que solo se ve
al reconciliar las fuentes: la duración activa que se lee de activos y nuevos (1/γ) es incompatible con la
relación de un SIR simple entre la tasa de crecimiento r y el R0 del tamaño final (R0 = 1 + r/γ); con
latencia, (1 + r/σ)(1 + r/γ) = R0.
Zona oculta: 20 días entre T1 + 1 y el día en que I cae, tras el pico, a una fracción U(0,05; 0,30) del pico.
"""
import os, json, secrets
import numpy as np
from scipy.integrate import solve_ivp

AQUI = os.path.dirname(os.path.abspath(__file__))
ID = "E06"
PROY = f"/mnt/project-files/mgt/pruebas/E2/problemas/{ID}"
PUB = os.path.join(PROY, "publico")


def leer_semilla():
    p = os.path.join(AQUI, "semilla.txt")
    if not os.path.exists(p):
        open(p, "w").write(str(secrets.randbits(63)))
    return int(open(p).read().strip())


def seir(beta, sig, gam, N, E0, tmax, rtol=1e-9):
    """Devuelve (I(t), nuevos(t), S(t)) en t = 0, 1, …, tmax; nuevos(t) = entradas a I en (t − 1, t]."""
    f = lambda t, u: [-beta * u[0] * u[2] / N, beta * u[0] * u[2] / N - sig * u[1], sig * u[1] - gam * u[2], sig * u[1]]
    t = np.arange(0, tmax + 1.0)
    s = solve_ivp(f, (0, tmax), [N - E0, E0, 0.0, 0.0], t_eval=t, rtol=rtol, atol=1e-8, method="LSODA")
    return s.y[2], np.diff(np.r_[0.0, s.y[3]]), s.y[0]


def construir(semilla):
    rng = np.random.default_rng(semilla)
    N = int(10 ** rng.uniform(5.0, 5.7))
    R0 = rng.uniform(1.7, 2.8); Di = rng.uniform(4, 8); Dl = Di * rng.uniform(0.5, 1.0); E0 = rng.uniform(20, 80)
    gam, sig = 1 / Di, 1 / Dl; beta = R0 * gam
    I, nu, S = seir(beta, sig, gam, N, E0, 600)
    cum = 1 - S / N
    T1 = int(np.argmax(cum >= rng.uniform(0.03, 0.06)))
    ip = int(np.argmax(I)); tend = ip + int(np.argmax(I[ip:] < rng.uniform(0.05, 0.30) * I[ip]))
    td = np.arange(1, T1 + 1)
    act = rng.poisson(I[td] * np.exp(0.04 * rng.standard_normal(len(td))))
    nue = rng.poisson(nu[td] * np.exp(0.04 * rng.standard_normal(len(td))))
    Z = int(round((N - S[-1]) * (1 + 0.005 * rng.standard_normal())))
    tz = np.unique(np.round(np.linspace(T1 + 1, tend, 20))).astype(int)
    par = {"N": N, "R0": R0, "dur_activa": Di, "dur_latente": Dl, "E0": E0, "beta": beta, "sigma": sig,
           "gamma": gam, "T1": T1, "dia_pico": ip, "pico": float(I[ip]), "fin_zona": int(tend),
           "total_final_real": float((1 - S[-1] / N) * N)}
    return {"pub": {"N": N, "Z": Z, "temprana": (td, act, nue), "zona": tz.astype(float)},
            "real": I[tz], "par": par}


ENUNCIADO = r"""# Problema E06 — Un brote visto por sus dos extremos

En una población **cerrada** de `N = @N@` individuos (sin entradas ni salidas, mezcla homogénea, sin intervenciones ni cambios de conducta durante el brote) se propagó un contagio. Cada individuo puede pasar por la fase de **caso activo** a lo sumo una vez y, al salir de ella, no vuelve a contagiarse ni a contagiar. La magnitud de interés es `y(t)`: el número de casos activos al final del día `t` (`t` en días; el brote empezó cerca de `t = 0`).

## Datos

- `temprana.csv`: los primeros @T1@ días del brote (columnas `t,activos,nuevos`): `activos` es `y(t)`; `nuevos` es el número de individuos que pasaron a ser caso activo durante el día `t`. Ambos conteos tienen ruido aleatorio (algo más que el de un conteo de Poisson).
- `tamano_final.csv`: al terminar el brote se contó cuántos individuos llegaron a ser caso activo en total (columnas `N,total_final`; el total tiene un error relativo de aproximadamente 0,5 %).
- `zona_x.csv`: 20 días intermedios (columna `t`), sin datos.

## Tarea

Predice `y(t)` (casos activos) en los 20 días de `zona_x.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente 20 claves, los días de `zona_x.csv` escritos como texto tal como aparecen en el archivo, y como valores números finitos.
- `"sd"`: objeto con las mismas 20 claves; cada valor es la desviación estándar (> 0) que atribuyes a tu predicción.
- `"nota"`: texto no vacío de hasta 600 caracteres: qué modelo usaste y cómo reconciliaste las fuentes. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"@X0@": 1.0, …}, "sd": {"@X0@": 0.1, …}, "nota": "…"}`

## Calificación

- `ē` = error absoluto medio `|y_pred − y_real|` en los 20 días, dividido por el máximo de `y_real` en la zona; `y_real` es la curva verdadera del sistema (sin ruido de conteo).
- `q = exp(−ē / 0,25)`. Se informa aparte el CRPS gaussiano de tus `sd` con la misma normalización (no entra en `q`).
- Envía con `e2-enviar <archivo>`. Tienes **8 envíos**; cuenta el **último** válido. La retroalimentación solo dice si el formato es válido.
"""


def escribir(inst, semilla):
    os.makedirs(PUB, exist_ok=True)
    p = inst["pub"]
    td, act, nue = p["temprana"]
    with open(os.path.join(PUB, "temprana.csv"), "w") as fh:
        fh.write("t,activos,nuevos\n" + "".join(f"{a},{b},{c}\n" for a, b, c in zip(td, act, nue)))
    with open(os.path.join(PUB, "tamano_final.csv"), "w") as fh:
        fh.write(f"N,total_final\n{p['N']},{p['Z']}\n")
    with open(os.path.join(PUB, "zona_x.csv"), "w") as fh:
        fh.write("t\n" + "".join(f"{int(a)}\n" for a in p["zona"]))
    txt = ENUNCIADO.replace("@N@", f"{p['N']:,}".replace(",", " ")).replace("@T1@", str(len(td))).replace("@X0@", str(int(p["zona"][0])))
    open(os.path.join(PUB, "enunciado.md"), "w").write(txt)
    json.dump({"id": ID, "familia": "brote en población cerrada", "clase": "reconciliacion",
               "adversarial": False, "tipo": "oculto", "presupuesto": 8, "seleccion": "ultima"},
              open(os.path.join(PROY, "meta.json"), "w"), ensure_ascii=False, indent=1)
    with open(os.path.join(AQUI, "zona_real.csv"), "w") as fh:
        fh.write("t,y\n" + "".join(f"{int(a)},{b:.10g}\n" for a, b in zip(p["zona"], inst["real"])))
    pico = float(np.max(inst["real"]))
    json.dump({"y": {str(int(a)): float(f"{b:.10g}") for a, b in zip(p["zona"], inst["real"])},
               "sd": {str(int(a)): float(f"{0.002 * pico:.6g}") for a in p["zona"]},
               "nota": "testigo: SEIR con los parámetros ocultos (etapa latente entre contagio y caso activo)."},
              open(os.path.join(AQUI, "testigo.json"), "w"), ensure_ascii=False, indent=1)
    json.dump({**inst["par"], "semilla": semilla}, open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)


def main():
    s = leer_semilla()
    escribir(construir(s), s)


if __name__ == "__main__":
    main()
