import numpy as np

def Z(f, R1, C1, R2, C2, rs):
    """Impedancia de entrada (kΩ) de la escalera rs+R1 — C1 || (R2 — C2). f en Hz, C en µF, R en kΩ."""
    w = 2 * np.pi * f * 1e-3  # kΩ·µF = ms -> ω en rad/ms
    s = 1j * w
    Y2 = 1 / (R2 + 1 / (s * C2))
    return rs + R1 + 1 / (s * C1 + Y2)

def escalon(t, R1, C1, R2, C2, g):
    """Voltaje en C2 (con ganancia g) ante escalón unitario en la entrada. t en ms."""
    a = R1 * C1 * R2 * C2; b = R1 * C1 + R2 * C2 + R1 * C2
    disc = np.sqrt(b * b - 4 * a)
    p1 = (-b + disc) / (2 * a); p2 = (-b - disc) / (2 * a)
    # H(s)=1/(a s^2 + b s + 1) = 1/(a (s-p1)(s-p2)); y = 1 + A1 e^{p1 t} + A2 e^{p2 t}
    A1 = p2 / (p1 - p2); A2 = -p1 / (p1 - p2)
    return g * (1 + A1 * np.exp(p1 * t) + A2 * np.exp(p2 * t))
