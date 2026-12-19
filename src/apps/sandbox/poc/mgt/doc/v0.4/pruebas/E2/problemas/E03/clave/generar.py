"""Generador del problema E03 (dos encuestas con definiciones distintas y una fuente parcial).

Modelo oculto (50 regiones)
- Covariables públicas: población, fracción rural, ingreso mediano.
- Núcleo C_r (ocupados sin autoconsumo) = pob·tasa_r, tasa_r ~ 0,40·(1 + 0,08·N(0,1)).
- Subgrupo S_r (autoconsumo agropecuario): S_r / C_r = exp(b0 + b1·rural + b2·ln(ingreso/9) + u_r),
  u_r ~ N(0; 0,05); b1 en [2,2; 3,0], b2 en [−0,8; −0,4], b0 tal que la razón vale ~0,05 con rural = 0,05.
- Verdad (definición amplia): T_r = C_r + S_r.
- Encuesta 1 (definición amplia, incluye S): T_r·(1 + 1,5 %·ε) en 25 regiones.
- Encuesta 2 (definición estricta, excluye S): C_r·(1 + 0,4 %·ε) en las 50 regiones.
- Padrón (fuente parcial): S_r·(1 + 2 %·ε) en 12 regiones al azar.
- Zona oculta: las 25 regiones sin encuesta 1.
"""
import os, sys, json, secrets, shutil
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
PID = "E03"
PUB_OFICIAL = f"/mnt/project-files/mgt/pruebas/E2/problemas/{PID}/publico"
META = {"id": PID, "familia": "encuestas con definiciones distintas", "clase": "reconciliacion",
        "adversarial": False, "tipo": "oculto", "presupuesto": 8, "seleccion": "ultima"}
METRICA = {"error": "relativo", "escala": 0.10}
R = 50


def razon(b, rural, ingreso):
    return np.exp(b[0] + b[1] * rural + b[2] * np.log(ingreso / 9.0))


def construir(semilla):
    rng = np.random.default_rng(semilla)
    pob = np.round(np.exp(np.log(300000) + 0.8 * rng.standard_normal(R)), -2)
    rural = rng.uniform(0.05, 0.85, R)
    ingreso = np.round(9.0 * np.exp(0.35 * rng.standard_normal(R) - 0.6 * (rural - 0.45)), 2)
    tasa = 0.40 * (1 + 0.08 * rng.standard_normal(R))
    C = pob * tasa
    b1 = rng.uniform(2.2, 3.0); b2 = rng.uniform(-0.8, -0.4)
    b0 = np.log(0.05) - b1 * 0.05
    b = [b0, b1, b2]
    u = 0.05 * rng.standard_normal(R)
    S = C * razon(b, rural, ingreso) * np.exp(u)
    T = C + S
    perm = rng.permutation(R)
    con1 = np.zeros(R, bool); con1[perm[:25]] = True
    con3 = np.zeros(R, bool); con3[rng.choice(R, 12, replace=False)] = True
    e1 = T * (1 + 0.015 * rng.standard_normal(R))
    e2 = C * (1 + 0.004 * rng.standard_normal(R))
    e3 = S * (1 + 0.02 * rng.standard_normal(R))
    par = {"b": b, "sigma_u": 0.05, "cv_enc1": 0.015, "cv_enc2": 0.004, "cv_padron": 0.02, "metrica": METRICA}
    return par, pob, rural, ingreso, C, S, T, con1, con3, e1, e2, e3


def escribir(semilla, pub, clave):
    par, pob, rural, ingreso, C, S, T, con1, con3, e1, e2, e3 = construir(semilla)
    ids = [f"R{i + 1:02d}" for i in range(R)]
    os.makedirs(pub, exist_ok=True)
    shutil.copy(os.path.join(AQUI, "enunciado.md"), os.path.join(pub, "enunciado.md"))
    with open(os.path.join(pub, "regiones.csv"), "w") as fh:
        fh.write("region,poblacion,frac_rural,ingreso_mediano\n" +
                 "".join(f"{ids[i]},{int(pob[i])},{rural[i]:.3f},{ingreso[i]:.2f}\n" for i in range(R)))
    with open(os.path.join(pub, "encuesta_hogares.csv"), "w") as fh:
        fh.write("region,ocupados\n" + "".join(f"{ids[i]},{int(round(e1[i]))}\n" for i in range(R) if con1[i]))
    with open(os.path.join(pub, "encuesta_establecimientos.csv"), "w") as fh:
        fh.write("region,ocupados\n" + "".join(f"{ids[i]},{int(round(e2[i]))}\n" for i in range(R)))
    with open(os.path.join(pub, "padron_autoconsumo.csv"), "w") as fh:
        fh.write("region,productores_autoconsumo\n" + "".join(f"{ids[i]},{int(round(e3[i]))}\n" for i in range(R) if con3[i]))
    zona = [i for i in range(R) if not con1[i]]
    with open(os.path.join(pub, "zona_x.csv"), "w") as fh:
        fh.write("id\n" + "".join(f"{ids[i]}\n" for i in zona))
    with open(os.path.join(clave, "zona_real.csv"), "w") as fh:
        fh.write("id,y\n" + "".join(f"{ids[i]},{T[i]:.3f}\n" for i in zona))
    json.dump(par, open(os.path.join(clave, "parametros.json"), "w"), indent=1)
    yt = e2 * (1 + razon(par["b"], rural, ingreso))
    json.dump({"y": {ids[i]: float(yt[i]) for i in zona}, "sd": {ids[i]: float(0.01 * yt[i]) for i in zona},
               "nota": "testigo: encuesta estricta por (1 + razón S/C verdadera, sin efecto regional)."},
              open(os.path.join(clave, "testigo.json"), "w"), indent=1)
    if pub == PUB_OFICIAL:
        json.dump(META, open(os.path.join(os.path.dirname(pub), "meta.json"), "w"), ensure_ascii=False, indent=1)


def main():
    ruta = os.path.join(AQUI, "semilla.txt")
    if not os.path.exists(ruta):
        open(ruta, "w").write(str(secrets.randbits(63)))
    escribir(int(open(ruta).read().strip()), PUB_OFICIAL, AQUI)


if __name__ == "__main__":
    if len(sys.argv) == 4:
        escribir(int(sys.argv[1]), sys.argv[2], sys.argv[3])
    else:
        main()
