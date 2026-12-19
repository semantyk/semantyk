"""Familia de mecanismos ocultos del problema M11 (sistemas lineales de dos variables acopladas,
respuesta estacionaria a una excitación periódica de frecuencia x).
Cada mecanismo: (y, z) = respuesta(x, p). Tipo de z: "fase" (arg de la respuesta) o "amplitud".
"""
import numpy as np

TIPO_Z = {"oscilador": "fase", "presa_depredador": "amplitud",
          "dos_vias": "fase", "lazo_dos_etapas": "amplitud"}
NOMBRES = list(TIPO_Z)


def respuesta(nombre, x, p):
    s = 1j * np.asarray(x, float)
    if nombre == "oscilador":            # m q'' + c q' + k q = F cos(xt)
        H = p["G"] / (1 + s / (p["Q"] * p["w0"]) + (s / p["w0"])**2)
        return np.abs(H), np.angle(H)
    if nombre == "presa_depredador":     # u' = -a u - b v + F cos(xt);  v' = c u - d v
        D = s**2 + (p["a"] + p["d"]) * s + (p["a"] * p["d"] + p["b"] * p["c"])
        return np.abs(p["F"] * (s + p["d"]) / D), np.abs(p["F"] * p["c"] / D)
    if nombre == "dos_vias":             # paso bajo + paso alto en paralelo, dos constantes de tiempo
        H = p["g1"] / (1 + s * p["t1"]) + p["g2"] * s * p["t2"] / (1 + s * p["t2"])
        return np.abs(H), np.angle(H)
    if nombre == "lazo_dos_etapas":      # dos etapas de primer orden con retroalimentación negativa
        X2 = p["G"] / ((1 + s * p["t1"]) * (1 + s * p["t2"]) + p["K"])
        return np.abs(X2), np.abs((1 + s * p["t2"]) * X2)
    raise ValueError(nombre)


def sortear(nombre, rng):
    """Parámetros y escala característica del rasgo intermedio (pico o valle): (p, x_L, x_H)."""
    U = lambda a, b: float(rng.uniform(a, b))
    r1, r2 = U(1.4, 2.0), U(1.4, 2.0)
    if nombre == "oscilador":
        w0 = 10**U(-1, 2)
        p = {"G": 10**U(-2, 2), "w0": w0, "Q": U(4, 15)}
        return p, w0 / r1, w0 * r2
    if nombre == "presa_depredador":
        w0 = 10**U(-1, 2); z = U(0.04, 0.12); f = U(0.2, 0.8)
        amort = 2 * z * w0; a, d = f * amort, (1 - f) * amort
        c = 10**U(-0.5, 0.5) * w0; b = (w0**2 - a * d) / c
        p = {"F": 10**U(-1, 2), "a": a, "b": b, "c": c, "d": d}
        return p, w0 / r1, w0 * r2
    if nombre == "dos_vias":
        t1 = 1 / 10**U(-1, 1.5); t2 = t1 / 10**U(1.3, 2.0)
        g1 = 10**U(-1, 2)
        p = {"g1": g1, "g2": g1 * 10**U(-0.5, 0.5), "t1": t1, "t2": t2}
        return p, U(0.35, 0.6) / t1, U(1.7, 2.8) / t2
    if nombre == "lazo_dos_etapas":
        t1 = 10**U(-2, 1); t2 = t1 * 10**U(-1, 1); z = U(0.05, 0.15)
        K = (t1 + t2)**2 / (4 * z**2 * t1 * t2) - 1
        w0 = np.sqrt((1 + K) / (t1 * t2))
        p = {"G": 10**U(-1, 2), "t1": t1, "t2": t2, "K": K}
        return p, w0 / r1, w0 * r2
    raise ValueError(nombre)


# parametrización libre (logaritmos) para el ajuste de la referencia
CLAVES = {"oscilador": ["G", "w0", "Q"], "presa_depredador": ["F", "a", "b", "c", "d"],
          "dos_vias": ["g1", "g2", "t1", "t2"], "lazo_dos_etapas": ["G", "t1", "t2", "K"]}
