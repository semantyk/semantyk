#!/usr/bin/env python3
# G05: tasa individual f(T)=a*exp(b(T-20)); campo: c * promedio de f sobre ciclo diario sinusoidal de amplitud Amp -> c a e^{b(mu-20)} I0(b Amp).
import json, os, numpy as np
from scipy.special import i0
K = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G05/publico"

def f_ind(T, a, b): return a*np.exp(b*(np.asarray(T, float)-20))
def f_campo(mu, amp, a, b, c): return c*a*np.exp(b*(np.asarray(mu, float)-20))*i0(b*np.asarray(amp, float))

def main():
    r = np.random.default_rng(int(open(os.path.join(K, "semilla.txt")).read().strip()))
    a = float(r.uniform(0.25, 0.45)); b = float(r.uniform(0.10, 0.13)); c = float(r.uniform(0.55, 0.8))
    Tl = np.round(r.uniform(10, 14, 20), 2)
    gl = f_ind(Tl, a, b)*np.exp(r.normal(0, 0.15, 20))
    mu = np.round(np.sort(r.uniform(12, 27, 30)), 2)
    amp = np.round(np.clip(1.0 + 0.5*(mu-12) + r.normal(0, 0.7, 30), 0.3, None), 2)
    gc = f_campo(mu, amp, a, b, c)*np.exp(r.normal(0, 0.04, 30))
    Tz = np.array([20, 24, 28, 32.0])
    muz = np.array([26, 28, 30, 14, 16, 22.0]); ampz = np.array([1.0, 2.0, 1.5, 9.0, 11.0, 12.0])
    real = [("i%02d" % (k+1), "individual", T, "", f_ind(T, a, b)) for k, T in enumerate(Tz)]
    real += [("e%02d" % (k+1), "estanque", m, am, f_campo(m, am, a, b, c)) for k, (m, am) in enumerate(zip(muz, ampz))]
    os.makedirs(PUB, exist_ok=True)
    with open(os.path.join(PUB, "laboratorio.csv"), "w") as fo:
        fo.write("T_C,tasa_dia\n")
        for x, y in zip(Tl, gl): fo.write(f"{x:.2f},{y:.5f}\n")
    with open(os.path.join(PUB, "estanques.csv"), "w") as fo:
        fo.write("estanque,T_media_C,amplitud_C,tasa_dia\n")
        for k, (x, am, y) in enumerate(zip(mu, amp, gc)): fo.write(f"P{k+1:02d},{x:.2f},{am:.2f},{y:.5f}\n")
    with open(os.path.join(PUB, "consultas.csv"), "w") as fo:
        fo.write("id,tipo,T_C_o_T_media_C,amplitud_C\n")
        for i, t, x, am, _ in real: fo.write(f"{i},{t},{x:g},{am if am == '' else f'{am:g}'}\n")
    json.dump({"a": a, "b": b, "c": c}, open(os.path.join(K, "parametros.json"), "w"), indent=1)
    with open(os.path.join(K, "y_real.csv"), "w") as fo:
        fo.write("id,y\n")
        for i, *_, y in real: fo.write(f"{i},{float(y):.8f}\n")

if __name__ == "__main__":
    main()
