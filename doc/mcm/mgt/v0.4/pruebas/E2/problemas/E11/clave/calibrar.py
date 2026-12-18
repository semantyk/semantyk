"""Calibración de E11.

- testigo: la relación verdadera (por conjuntos de átomos).
- identificable: tabla de contingencia; fondo de ruido modelado como b_ij = α·r_i + β·c_j + γ (el reemplazo
  uniforme produce exactamente esa forma), ajustado por mínimos cuadrados robustos sobre las celdas bajas;
  una celda es "real" si su exceso sobre el fondo es significativo (Poisson). Con las celdas reales, como
  cada esquema es una partición: B_j ⊆ A_i si B_j solo toca a A_i, etc.
- ingenua: proporciones condicionales crudas P(B=j|A=i), P(A=i|B=j) con umbrales 0,9 (inclusión) y 0,05
  (solapamiento).
"""
import os, json, tempfile, importlib.util
import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E11/publico"
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
TMP = tempfile.mkdtemp()

ob = pd.read_csv(os.path.join(PUB, "objetos.csv"))
cA = sorted(pd.read_csv(os.path.join(PUB, "esquema_A.csv")).codigo)
cB = sorted(pd.read_csv(os.path.join(PUB, "esquema_B.csv")).codigo)
N = pd.crosstab(ob.cat_A, ob.cat_B).reindex(index=cA, columns=cB, fill_value=0).values.astype(float)
r = N.sum(1); c = N.sum(0); n = N.sum()


def escribir(nombre, rel):
    p = os.path.join(TMP, nombre)
    with open(p, "w") as fh:
        fh.write("a,b,relacion\n")
        for (i, j), t in rel.items():
            if t != "disjunta":
                fh.write(f"{cA[i]},{cB[j]},{t}\n")
    return p


def desde_soporte(S):
    rel = {}
    for i in range(len(cA)):
        for j in range(len(cB)):
            if not S[i, j]:
                rel[(i, j)] = "disjunta"; continue
            b_en_a = S[:, j].sum() == 1  # B_j solo toca A_i
            a_en_b = S[i, :].sum() == 1
            rel[(i, j)] = ("equivalente" if a_en_b and b_en_a else "mas_amplia" if b_en_a
                           else "mas_estrecha" if a_en_b else "solapada")
    return rel


# identificable
X = np.c_[np.repeat(r[:, None], len(cB), 1).ravel(), np.repeat(c[None, :], len(cA), 0).ravel(), np.ones(N.size)]
y = N.ravel()
bajo = y <= np.quantile(y, 0.6)
for _ in range(6):
    coef, *_ = np.linalg.lstsq(X[bajo], y[bajo], rcond=None)
    fondo = np.clip(X @ coef, 0.3, None)
    z = (y - fondo) / np.sqrt(fondo)
    bajo = z < 3.0
S = ((y - fondo) > 3.5 * np.sqrt(fondo) + 2).reshape(N.shape)
ident = desde_soporte(S)

# ingenua
P = N / r[:, None]; R = N / c[None, :]
ing = {}
for i in range(len(cA)):
    for j in range(len(cB)):
        p, q_ = P[i, j], R[i, j]
        ing[(i, j)] = ("equivalente" if p >= 0.9 and q_ >= 0.9 else "mas_amplia" if q_ >= 0.9 else
                       "mas_estrecha" if p >= 0.9 else "solapada" if max(p, q_) >= 0.10 else "disjunta")
# ingenua 2: soporte = cualquier celda con al menos 1 % de la fila o de la columna, misma lógica de particiones
S2 = (P >= 0.03) | (R >= 0.03)
ing2 = desde_soporte(S2)


def corto(res):
    d = {k: (round(res[k], 4) if k == "q" else res[k]) for k in ("q", "valido", "resuelto")}
    if "detalle" in res:
        d.update({k: round(res["detalle"][k], 3) for k in ("precision", "exhaustividad")})
    return d


print(f"ruido estimado (identificable): coef={np.round(coef, 4)}")
print("| referencia | q |\n|---|---|")
print("| testigo (relación verdadera) |", corto(v.calificar(os.path.join(AQUI, "testigo.csv"))), "|")
print("| identificable (fondo de ruido + soporte en particiones) |", corto(v.calificar(escribir("id.csv", ident))), "|")
print("| ingenua (proporciones crudas, umbrales 0,9/0,10) |", corto(v.calificar(escribir("in.csv", ing))), "|")
print("| ingenua 2 (soporte crudo >=3 %, lógica de particiones) |", corto(v.calificar(escribir("in2.csv", ing2))), "|")
casos = {"vacio.csv": "", "encabezado_malo.csv": "x,y,z\nA01,B01,solapada\n",
         "relacion_mala.csv": "a,b,relacion\nA01,B01,parecida\n", "codigo_malo.csv": "a,b,relacion\nA99,B01,solapada\n",
         "repetido.csv": f"a,b,relacion\n{cA[0]},{cB[0]},solapada\n{cA[0]},{cB[0]},disjunta\n"}
for nom, cont in casos.items():
    p = os.path.join(TMP, nom); open(p, "w").write(cont)
    print(f"inválida {nom}:", corto(v.calificar(p)), v.calificar(p)["retro"])
print("inexistente:", corto(v.calificar(os.path.join(TMP, "no.csv"))))
