"""Generador del problema E24 (sistema con cantidad conservada oculta). Lee la semilla de semilla.txt (la
crea con `secrets` si no existe) y escribe los datos públicos y la clave.

Modelo oculto: dx/dt = v, dv/dt = −V'(x), V(x) = a x²/2 + b x³/3 + c x⁴/4 (pozo único asimétrico; b² < 4ac).
Cantidad conservada: E = v²/2 + V(x).
Experimento 1: condición inicial (x0, v0) publicada, energía baja; se observa x(t) con ruido.
Experimento 2: condición inicial NO publicada, energía alta; se observa v(t) con ruido (x queda definida
solo hasta una constante si se integra v).
Experimento 3: condición inicial publicada, energía intermedia (orbita fuera del rango del exp. 1);
verdad: x(t) y v(t) exactos en 60 instantes.
"""
import os, json, secrets
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E24/publico"
DT, T_OBS = 0.05, 24.0
T_PRED = np.round(np.arange(1, 61) * 0.5, 2)   # 0,5 … 30
RUIDO = 0.01


def semilla():
    p = os.path.join(AQUI, "semilla.txt")
    if not os.path.exists(p):
        open(p, "w").write(str(secrets.randbits(63)))
    return int(open(p).read().strip())


def V(x, a, b, c):
    return a * x ** 2 / 2 + b * x ** 3 / 3 + c * x ** 4 / 4


def integrar(x0, v0, t, a, b, c):
    f = lambda _t, s: [s[1], -(a * s[0] + b * s[0] ** 2 + c * s[0] ** 3)]
    sol = solve_ivp(f, (0, t[-1]), [x0, v0], t_eval=t, method="DOP853", rtol=1e-11, atol=1e-12)
    return sol.y[0], sol.y[1]


def ci_con_energia(rng, E, a, b, c):
    """Condición inicial con energía E en un punto aleatorio de la órbita."""
    xr = brentq(lambda x: V(x, a, b, c) - E, 0, 50)
    xl = brentq(lambda x: V(x, a, b, c) - E, -50, 0)
    x0 = rng.uniform(xl * 0.8, xr * 0.8)
    v0 = np.sqrt(2 * (E - V(x0, a, b, c))) * rng.choice([-1, 1])
    return float(x0), float(v0), xl, xr


def main():
    rng = np.random.default_rng(semilla())
    a = rng.uniform(0.6, 1.6); c = rng.uniform(0.3, 1.0)
    b = rng.choice([-1, 1]) * rng.uniform(0.55, 0.85) * 2 * np.sqrt(a * c)
    E1 = rng.uniform(0.08, 0.15) * a
    E3 = E1 * rng.uniform(3.0, 4.5)
    E2 = E3 * rng.uniform(1.8, 2.5)
    t = np.round(np.arange(0, T_OBS + 1e-9, DT), 4)
    x1, v1, xl1, xr1 = ci_con_energia(rng, E1, a, b, c)
    X1, _ = integrar(x1, v1, t, a, b, c)
    x2, v2, xl2, xr2 = ci_con_energia(rng, E2, a, b, c)
    _, V2 = integrar(x2, v2, t, a, b, c)
    x3, v3, xl3, xr3 = ci_con_energia(rng, E3, a, b, c)
    X3, V3 = integrar(x3, v3, np.r_[0.0, T_PRED], a, b, c)
    X3, V3 = X3[1:], V3[1:]
    ox = X1 + RUIDO * (xr1 - xl1) * rng.standard_normal(len(t))
    ov = V2 + RUIDO * np.sqrt(2 * E2) * 2 * rng.standard_normal(len(t))
    os.makedirs(PUB, exist_ok=True)
    with open(os.path.join(PUB, "experimento1.csv"), "w") as fh:
        fh.write("t,x\n" + "".join(f"{ti:.2f},{xi:.6f}\n" for ti, xi in zip(t, ox)))
    with open(os.path.join(PUB, "experimento2.csv"), "w") as fh:
        fh.write("t,v\n" + "".join(f"{ti:.2f},{vi:.6f}\n" for ti, vi in zip(t, ov)))
    json.dump({"experimento1": {"x0": round(x1, 6), "v0": round(v1, 6)},
               "experimento3": {"x0": round(x3, 6), "v0": round(v3, 6)}},
              open(os.path.join(PUB, "condiciones_iniciales.json"), "w"), indent=1)
    with open(os.path.join(PUB, "tiempos_prediccion.csv"), "w") as fh:
        fh.write("id,t\n" + "".join(f"{i + 1},{ti:.2f}\n" for i, ti in enumerate(T_PRED)))
    # la verdad se calcula desde la CI publicada (redondeada) para que el testigo sea exacto
    X3, V3 = integrar(round(x3, 6), round(v3, 6), np.r_[0.0, T_PRED], a, b, c)
    with open(os.path.join(AQUI, "verdad.csv"), "w") as fh:
        fh.write("id,t,x,v\n" + "".join(f"{i + 1},{ti:.2f},{xi:.10g},{vi:.10g}\n"
                                        for i, (ti, xi, vi) in enumerate(zip(T_PRED, X3[1:], V3[1:]))))
    json.dump({"a": a, "b": b, "c": c, "E1": E1, "E2": E2, "E3": E3, "ci2": [x2, v2],
               "rango_x": {"exp1": [xl1, xr1], "exp2": [xl2, xr2], "exp3": [xl3, xr3]},
               "ruido_x": RUIDO * (xr1 - xl1), "ruido_v": RUIDO * np.sqrt(2 * E2) * 2},
              open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
