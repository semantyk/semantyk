"""G12: ley de fuerza central a partir de órbitas vistas desde dos marcos (uno gira)."""
import json, os, numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
D = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G12/publico"

def main():
    seed = int(open(os.path.join(D, "semilla.txt")).read().strip())
    rng = np.random.default_rng(seed)
    A = rng.uniform(0.8, 1.2); p = rng.uniform(1.4, 1.9); lam = rng.uniform(5.0, 8.0)
    om = rng.choice([-1, 1]) * rng.uniform(0.05, 0.08)   # rad/s del marco de la cámara B
    ruido = 2e-4
    a = lambda r: A * r ** (-p) * np.exp(-r / lam)       # aceleración hacia el centro
    U = lambda r: -quad(a, r, 50)[0]
    def orbita(rp, ra, sentido):
        # velocidad tangencial en el apocentro para que el pericentro sea rp
        La2 = 2 * (U(ra) - U(rp)) / (1 / rp ** 2 - 1 / ra ** 2)
        v = np.sqrt(La2) / ra
        f = lambda t, s: [s[2], s[3], -a(np.hypot(s[0], s[1])) * s[0] / np.hypot(s[0], s[1]), -a(np.hypot(s[0], s[1])) * s[1] / np.hypot(s[0], s[1])]
        th = rng.uniform(0, 2 * np.pi)
        s0 = [ra * np.cos(th), ra * np.sin(th), -sentido * v * np.sin(th), sentido * v * np.cos(th)]
        return f, s0
    os.makedirs(PUB, exist_ok=True)
    regs = {"A": [(1.0, 1.9, 1), (1.2, 2.2, -1), (1.05, 1.6, 1)], "B": [(2.6, 3.8, 1), (2.9, 4.2, 1), (2.7, 3.4, -1)]}
    dt = {"A": 0.05, "B": 0.12}; N = 500
    for cam, lista in regs.items():
        with open(os.path.join(PUB, f"camara_{cam}.csv"), "w") as fo:
            fo.write("orbita,t_s,x_m,y_m\n")
            for k, (rp, ra, sen) in enumerate(lista):
                f, s0 = orbita(rp, ra, sen)
                t = np.arange(N) * dt[cam]
                sol = solve_ivp(f, (0, t[-1]), s0, t_eval=t, rtol=1e-11, atol=1e-12, method="DOP853")
                x, y = sol.y[0], sol.y[1]
                if cam == "B":
                    c, s = np.cos(om * t), np.sin(om * t)
                    x, y = c * x + s * y, -s * x + c * y      # coordenadas en el marco que gira con om
                x = x + rng.normal(0, ruido, N); y = y + rng.normal(0, ruido, N)
                for j in range(N):
                    fo.write(f"{cam}{k+1},{t[j]:.3f},{x[j]:.6f},{y[j]:.6f}\n")
    rq = np.concatenate([np.sort(rng.uniform(0.55, 0.9, 6)), np.sort(rng.uniform(4.6, 7.0, 6))])
    ids = [f"q{j+1:02d}" for j in range(12)]
    y = {i: float(a(r)) for i, r in zip(ids, rq)}
    with open(os.path.join(PUB, "consultas.csv"), "w") as fo:
        fo.write("id,r_m\n")
        for i, r in zip(ids, rq):
            fo.write(f"{i},{r:.4f}\n")
    json.dump({"A": A, "p": p, "lambda": lam, "omega_B": om, "ruido_m": ruido, "ley": "a(r)=A r^-p exp(-r/lambda)"},
              open(os.path.join(D, "parametros.json"), "w"), indent=1)
    json.dump({"ids": ids, "y": y, "escala": 0.16}, open(os.path.join(D, "verdad.json"), "w"), indent=1)
    if os.path.exists(os.path.join(D, "enunciado.md")):
        open(os.path.join(PUB, "enunciado.md"), "w", encoding="utf-8").write(open(os.path.join(D, "enunciado.md"), encoding="utf-8").read())

if __name__ == "__main__":
    main()
