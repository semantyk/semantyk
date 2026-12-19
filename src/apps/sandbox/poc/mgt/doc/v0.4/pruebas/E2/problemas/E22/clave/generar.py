"""Generador del problema E22 (dos micrófonos, dos fuentes). Lee la semilla de semilla.txt (la crea con
`secrets` si no existe) y escribe los datos públicos y la clave.

Modelo oculto (sin reverberación): x_m(t) = gA_m·A(t − dA_m) + gB_m·B(t − dB_m) + ruido_m, m = 1, 2,
con retardos fraccionarios (muestras) y ganancias ocultas, distintas por fuente y micrófono.
A y B: ruido filtrado por resonadores distintos pero con espectros muy solapados, encendidos y apagados
por envolventes suaves. A suena sola en los primeros 0,25 s (declarado). B suena sola en un tramo oculto.
Ambas suenan en el intervalo objetivo. Objetivo: la contribución de A al micrófono 1, gA_1·A(t − dA_1).
"""
import os, json, secrets
import numpy as np
from scipy.signal import lfilter

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E22/publico"
FS = 8000
NT = 32000          # 4 s publicados
NL = 32768          # búfer circular para los retardos fraccionarios
INI, FIN = 16000, 20000   # intervalo objetivo (muestras)
SNR_DB = 40.0


def semilla():
    p = os.path.join(AQUI, "semilla.txt")
    if not os.path.exists(p):
        open(p, "w").write(str(secrets.randbits(63)))
    return int(open(p).read().strip())


def resonador(rng, f0, r, n):
    w = 2 * np.pi * f0 / FS
    a = [1, -2 * r * np.cos(w), r * r]
    x = lfilter([1], a, rng.standard_normal(n + 2000))[2000:]
    return x / x.std()


def envolvente(tramos, n, rampa=160):
    e = np.zeros(n)
    for a, b in tramos:
        e[a:b] = 1.0
    k = np.hanning(2 * rampa + 1); k /= k.sum()
    return np.convolve(e, k, mode="same")


def retrasar(x, d):
    X = np.fft.rfft(x)
    w = 2 * np.pi * np.fft.rfftfreq(len(x))
    return np.fft.irfft(X * np.exp(-1j * w * d), n=len(x))


def main():
    rng = np.random.default_rng(semilla())
    fA = rng.uniform(450, 750); fB = fA * rng.uniform(1.35, 1.8)
    A = resonador(rng, fA, rng.uniform(0.90, 0.94), NL) * (1 + 0.5 * np.sin(2 * np.pi * rng.uniform(2, 5) * np.arange(NL) / FS))
    A2 = resonador(rng, fA * rng.uniform(2.0, 2.6), 0.85, NL)
    A = A + 0.5 * A2
    B = resonador(rng, fB, rng.uniform(0.88, 0.93), NL) * (1 + 0.5 * np.sin(2 * np.pi * rng.uniform(2, 5) * np.arange(NL) / FS + 1.3))
    # tramos: A sola 0–0,25 s; B sola en un tramo oculto de 0,2 s; silencios cortos aleatorios fuera del objetivo
    s = int(0.25 * FS)
    b_solo_ini = int(rng.uniform(0.6, 1.4) * FS); b_solo_fin = b_solo_ini + int(0.2 * FS)
    tramosA = [(0, b_solo_ini), (b_solo_fin, NT)]
    huecoA = int(rng.uniform(2.8, 3.4) * FS)           # otro silencio breve de A, fuera del objetivo
    tramosA = [(0, b_solo_ini), (b_solo_fin, huecoA), (huecoA + int(0.12 * FS), NT)]
    huecoB = int(rng.uniform(0.35, 0.5) * FS)
    tramosB = [(s, huecoB), (huecoB + int(0.08 * FS), NT - 300)]
    eA, eB = envolvente(tramosA, NL), envolvente(tramosB, NL)
    eB[:s] = 0; eB[NT - 300:] = 0
    A *= eA; B *= eB
    gA = rng.uniform(0.6, 1.4, 2)
    # razones de ganancia entre micrófonos bien distintas para A y B
    while True:
        gB = rng.uniform(0.6, 1.4, 2)
        if abs(gA[1] / gA[0] - gB[1] / gB[0]) > 0.45:
            break
    dA = rng.uniform(1, 22, 2); dB = rng.uniform(1, 22, 2)
    while abs((dA[1] - dA[0]) - (dB[1] - dB[0])) < 4:
        dB = rng.uniform(1, 22, 2)
    cA = [gA[m] * retrasar(A, dA[m])[:NT] for m in range(2)]
    cB = [gB[m] * retrasar(B, dB[m])[:NT] for m in range(2)]
    # balance: en el intervalo objetivo, potencia de B en el mic. 1 = razón · potencia de A en el mic. 1
    razon = rng.uniform(0.8, 1.3)
    k = np.sqrt(razon * np.var(cA[0][INI:FIN]) / np.var(cB[0][INI:FIN]))
    gB = gB * k
    cB = [c * k for c in cB]
    x = []
    for m in range(2):
        lim = cA[m] + cB[m]
        sd = lim.std() * 10 ** (-SNR_DB / 20)
        x.append(lim + sd * rng.standard_normal(NT))
    os.makedirs(PUB, exist_ok=True)
    with open(os.path.join(PUB, "microfonos.csv"), "w") as fh:
        fh.write("n,x1,x2\n" + "".join(f"{n},{x[0][n]:.6f},{x[1][n]:.6f}\n" for n in range(NT)))
    np.save(os.path.join(AQUI, "contribuciones.npy"), np.vstack([cA[0], cA[1], cB[0], cB[1]]))
    with open(os.path.join(AQUI, "objetivo.csv"), "w") as fh:
        fh.write("n,a1\n" + "".join(f"{n},{cA[0][n]:.8f}\n" for n in range(INI, FIN)))
    json.dump({"fs": FS, "NT": NT, "intervalo": [INI, FIN], "fA": fA, "fB": fB, "gA": gA.tolist(), "gB": gB.tolist(),
               "dA": dA.tolist(), "dB": dB.tolist(), "tramosA": tramosA, "tramosB": tramosB,
               "b_solo": [b_solo_ini, b_solo_fin], "snr_db": SNR_DB, "razon_potencia_B_A_mic1": razon},
              open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
