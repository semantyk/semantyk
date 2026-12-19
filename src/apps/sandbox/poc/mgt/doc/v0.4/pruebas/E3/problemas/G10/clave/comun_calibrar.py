import json, os, tempfile, sys
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _D)
from verificar import calificar

def evaluar(nombre, y, sd, ids):
    d = tempfile.mkdtemp()
    p = os.path.join(d, "r.json")
    json.dump({"y": {i: float(v) for i, v in zip(ids, y)}, "sd": {i: float(v) for i, v in zip(ids, sd)}, "nota": nombre}, open(p, "w"))
    r = calificar(p)
    print(f"| {nombre:<14} | {r['q']:.3f} | {r['valor']:.4f} | {r['detalle']['crps']:.4f} |")
    return r["q"]

def invalidas(ids):
    d = tempfile.mkdtemp()
    casos = {
        "texto no JSON": "esto no es json",
        "faltan claves": json.dumps({"y": {ids[0]: 1.0}, "sd": {ids[0]: 1.0}, "nota": ""}),
        "sd negativa": json.dumps({"y": {i: 1.0 for i in ids}, "sd": {i: -1.0 for i in ids}, "nota": ""}),
    }
    for k, txt in casos.items():
        p = os.path.join(d, "x.json"); open(p, "w").write(txt)
        r = calificar(p)
        print(f"| inválida: {k:<14} | valido={r['valido']} q={r['q']} | {r['retro']} |")
