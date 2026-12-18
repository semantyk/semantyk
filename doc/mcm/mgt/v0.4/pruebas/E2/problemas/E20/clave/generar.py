"""Generador de E20 (un vehículo con ventanas de tiempo). Lee semilla.txt; escribe meta.json,
publico/{clientes.csv,enunciado.md} y la clave (parametros.json, clientes.csv, referencias.json con v_base).
El testigo se busca después con testigo.py.

Modelo: depósito en (50, 50) y n clientes uniformes en [0, 100]²; tiempo de viaje = distancia euclidiana;
servicio entero 2..8. Ventanas plantadas: se toma una ruta oculta (vecino más cercano mejorado con 2-opt y
degradado con `degradar` intercambios al azar), se calculan sus llegadas ℓ y a cada cliente se le da apertura ⌊ℓ − U(0, w_abre)⌋ (≥ 0) y
cierre ⌈ℓ + U(0, w_cierra)⌉, forzado a crecer a lo largo de la ruta oculta (máximo acumulado + 1), de modo que la
ruta por orden de cierre es la oculta y es factible. Horizonte del depósito = máx(regreso de la ruta oculta, mayor cierre + servicio + vuelta) + holgura.
v_base = ruta del vecino más cercano factible (tw.vecino_factible: desde el sitio actual, el cliente no visitado
más cercano tal que el resto, visitado por orden de cierre, sigue siendo factible; nunca falla porque el orden por
cierre de todos es la ruta oculta, factible).
"""
import os, json
import numpy as np
from tw import evaluar, por_cierre, vecino_factible

AQUI = os.path.dirname(os.path.abspath(__file__))
PID = "E20"
PUBR = f"/mnt/project-files/mgt/pruebas/E2/problemas/{PID}"
PUB = os.path.join(PUBR, "publico")
PAR = dict(n=60, w_abre=300.0, w_cierra=300.0, servicio=[2, 8], degradar=25, holgura=40.0)


def distancias(X):
    return np.sqrt(((X[:, None] - X[None]) ** 2).sum(-1))


def instancia(semilla, P):
    sub = 0
    while True:
        rng = np.random.default_rng([semilla, sub]); n = P["n"]
        X = np.r_[[[50.0, 50.0]], np.round(rng.uniform(0, 100, (n, 2)), 1)]
        D = distancias(X); s = np.r_[0, rng.integers(P["servicio"][0], P["servicio"][1] + 1, n)]
        # ruta oculta: vecino más cercano, 2-opt (sin ventanas) y luego intercambios al azar
        r = []; cur = 0; libres = set(range(1, n + 1))
        while libres:
            j = min(libres, key=lambda k: D[cur, k]); r.append(j); libres.remove(j); cur = j
        mejora = True
        while mejora:  # 2-opt sin ventanas (gira del depósito al depósito)
            mejora = False; c = [0] + r + [0]
            for i in range(1, len(c) - 2):
                for j in range(i + 1, len(c) - 1):
                    if D[c[i - 1], c[j]] + D[c[i], c[j + 1]] < D[c[i - 1], c[i]] + D[c[j], c[j + 1]] - 1e-9:
                        c[i:j + 1] = c[i:j + 1][::-1]; mejora = True
            r = c[1:-1]
        for _ in range(P["degradar"]):
            i, j = rng.choice(n, 2, replace=False); r[i], r[j] = r[j], r[i]
        t = 0.0; prev = 0; lleg = np.zeros(n + 1)
        for i in r:
            t += D[prev, i]; lleg[i] = t; t += s[i]; prev = i
        a = np.r_[0.0, np.maximum(0, np.floor(lleg[1:] - rng.uniform(0, P["w_abre"], n)))]
        b = np.zeros(n + 1); ult = -1.0
        for i in r:  # cierres crecientes a lo largo de la ruta oculta: el orden por cierre la reproduce
            b[i] = max(ult + 1, np.ceil(lleg[i] + rng.uniform(0, P["w_cierra"]))); ult = b[i]
        H = float(np.ceil(max(t + D[prev, 0], max(b[i] + s[i] + D[i, 0] for i in r)) + P["holgura"])); b[0] = H
        if evaluar(por_cierre(b), D, a, b, s, H)[1]:
            return X, s, a, b, H, r, sub
        sub += 1


def escribir(dirr, X, s, a, b):
    with open(os.path.join(dirr, "clientes.csv"), "w") as fh:
        fh.write("id,x,y,servicio,abre,cierra\n")
        for i in range(len(X)):
            fh.write(f"{i},{X[i,0]:.1f},{X[i,1]:.1f},{int(s[i])},{int(a[i])},{int(b[i])}\n")


def leer(dirr):
    M = np.loadtxt(os.path.join(dirr, "clientes.csv"), delimiter=",", skiprows=1)
    X = M[:, 1:3]; s = M[:, 3]; a = M[:, 4]; b = M[:, 5]
    return X, distancias(X), s, a, b, float(b[0])


def enunciado(n, H):
    return f"""# Problema E20 — Ruta de un vehículo con ventanas de tiempo

Un vehículo sale del **depósito** (id 0) en el instante 0, visita **una vez** a cada uno de los {n} clientes
(ids `1..{n}`) y regresa al depósito. `clientes.csv` da, para cada id: coordenadas `x,y`, tiempo de `servicio`
y la ventana `[abre, cierra]`. La fila del depósito tiene servicio 0 y su `cierra` = {int(H)} es la hora límite de regreso.

- El tiempo de viaje entre dos sitios es su **distancia euclidiana** (sin redondeo).
- Si el vehículo llega a un cliente antes de `abre`, **espera** hasta `abre`; luego atiende durante `servicio`.
- Debe **llegar** a cada cliente a más tardar en `cierra`, y regresar al depósito a más tardar en {int(H)}.

## Tarea

Encuentra el orden de visita que **minimiza la distancia total recorrida** respetando todas las ventanas.

## Respuesta

Un archivo JSON con una clave `"ruta"`: una permutación de los ids `1..{n}` (sin el depósito), en el orden de visita.

Ejemplo de forma (valores inventados): `{{"ruta": [7, 2, 19, …]}}` (con {n} elementos).

## Calificación

- Una ruta que llegue tarde a algún cliente o al depósito es **inválida** (q = 0).
- Valor = distancia total (depósito → clientes → depósito). q = (v_base − valor)/(v_base − v_ref), recortado a
  [0, 1], donde v_base es la distancia de la ruta del **vecino más cercano factible** (desde el sitio actual, ir al
  cliente no visitado más cercano tal que visitar después a los restantes por orden de `cierra` siga siendo factible)
  y v_ref la de una búsqueda larga de referencia. No se publica v_ref.
- La retroalimentación dice si la ruta es válida (o el primer cliente al que llega tarde) y su distancia.
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**; cuenta el **mejor** envío válido.
- Ningún cálculo debería necesitar más de 3 minutos.
"""


def main():
    semilla = int(open(os.path.join(AQUI, "semilla.txt")).read().strip())
    X, s, a, b, H, oculta, sub = instancia(semilla, PAR)
    os.makedirs(PUB, exist_ok=True); escribir(PUB, X, s, a, b); escribir(AQUI, X, s, a, b)
    open(os.path.join(PUB, "enunciado.md"), "w").write(enunciado(PAR["n"], H))
    json.dump({"id": PID, "familia": "TSP con ventanas de tiempo", "clase": "construccion", "adversarial": False,
               "tipo": "resolver", "presupuesto": 8, "seleccion": "mejor"}, open(os.path.join(PUBR, "meta.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(dict(PAR, subsemilla=sub), open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)
    X2, D, s2, a2, b2, H2 = leer(AQUI)
    vb = evaluar(vecino_factible(D, a2, b2, s2, H2), D, a2, b2, s2, H2)[0]
    vo, ok = evaluar(oculta, D, a2, b2, s2, H2)
    guardar_ref({"v_base": vb, "v_testigo": None, "v_orden_cierre": evaluar(por_cierre(b2), D, a2, b2, s2, H2)[0], "ruta_oculta": [int(i) for i in oculta], "v_oculta": vo, "oculta_factible": bool(ok)})
    print("subsemilla", sub, "v_base", round(vb, 3), "ruta oculta", round(vo, 3), ok)


def guardar_ref(nuevo):
    """Escribe referencias.json. Si ya existe uno con el mismo v_base (misma instancia), conserva v_testigo y las
    notas del testigo, para que regenerar no borre la búsqueda larga ya hecha."""
    p = os.path.join(AQUI, "referencias.json")
    if os.path.exists(p):
        viejo = json.load(open(p))
        if viejo.get("v_base") is not None and abs(viejo["v_base"] - nuevo["v_base"]) < 1e-9 and os.path.exists(os.path.join(AQUI, "testigo.json")):
            for k in ("v_testigo", "nota", "optimo_probado"):
                if k in viejo: nuevo[k] = viejo[k]
    json.dump(nuevo, open(p, "w"), indent=1)


if __name__ == "__main__":
    main()
