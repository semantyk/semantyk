import json, os, tempfile, sys
_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _DIR)
import verificar

def evaluar(nombre, y, sd):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump({"y": y, "sd": sd, "nota": nombre}, f); ruta = f.name
    r = verificar.calificar(ruta); os.unlink(ruta)
    return r

def invalidas(claves):
    casos = {"no_json": "esto no es json",
             "faltan_claves": json.dumps({"y": {claves[0]: 1.0}, "sd": {claves[0]: 1.0}}),
             "sd_negativa": json.dumps({"y": {k: 1.0 for k in claves}, "sd": {k: -1.0 for k in claves}})}
    out = []
    for n, txt in casos.items():
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            f.write(txt); ruta = f.name
        r = verificar.calificar(ruta); os.unlink(ruta)
        out.append((n, r["valido"], r["q"], r["retro"]))
    return out

def tabla(filas, claves):
    print("| referencia | q | error_rel_medio | crps |")
    print("| --- | --- | --- | --- |")
    for n, (y, sd) in filas.items():
        r = evaluar(n, y, sd)
        print("| %s | %.3f | %.4f | %.4f |" % (n, r["q"], r["valor"], r["detalle"]["crps"]))
    print("\nEntradas inválidas:")
    for n, v, q, retro in invalidas(claves):
        print("  %s: valido=%s q=%.1f retro=%s" % (n, v, q, retro))
