"""Verificador del problema E15 (tipo oculto). calificar(ruta) -> dict; nunca lanza excepciones.

Respuesta: CSV u,v con los candidatos declarados aristas. Métrica: F1 sobre los candidatos;
q = exp(-max(0, F1_ref - F1)/0.15), F1_ref = F1 del clasificador bayesiano con el modelo verdadero.
"""
import os, csv, io, json, math

_AQUI = os.path.dirname(os.path.abspath(__file__))
_RETRO_OK = "formato válido; se califica al final"


def _invalido(msg):
    return {"q": 0.0, "valido": False, "resuelto": False, "retro": msg}


def calificar(ruta_respuesta):
    try:
        try:
            with open(ruta_respuesta, "r", encoding="utf-8-sig") as fh:
                texto = fh.read()
        except Exception:
            return _invalido("respuesta inválida: no se pudo leer el archivo (UTF-8)")
        if not texto.strip():
            return _invalido("respuesta inválida: archivo vacío")
        ref = json.load(open(os.path.join(_AQUI, "referencia.json")))
        real = {}
        with open(os.path.join(_AQUI, "candidatos_real.csv"), newline="") as fh:
            for f in csv.DictReader(fh):
                real[frozenset((f["u"], f["v"]))] = f["arista"] == "1"
        try:
            filas = [f for f in csv.reader(io.StringIO(texto)) if any(c.strip() for c in f)]
        except Exception:
            return _invalido("respuesta inválida: no es CSV legible")
        if [c.strip().lower() for c in filas[0][:2]] != ["u", "v"]:
            return _invalido("respuesta inválida: el encabezado debe ser u,v")
        pred = set()
        for f in filas[1:]:
            if len(f) < 2:
                return _invalido("respuesta inválida: fila con menos de 2 columnas")
            par = frozenset((f[0].strip().lower(), f[1].strip().lower()))
            if par not in real:
                return _invalido(f"respuesta inválida: el par ({f[0].strip()},{f[1].strip()}) no está en candidatos.csv")
            if par in pred:
                return _invalido(f"respuesta inválida: par repetido ({f[0].strip()},{f[1].strip()})")
            pred.add(par)
        pos = {p for p, r in real.items() if r}
        tp = len(pred & pos)
        prec = tp / len(pred) if pred else 0.0
        exh = tp / len(pos) if pos else 0.0
        f1 = 2 * tp / (len(pred) + len(pos)) if (pred or pos) else 0.0
        q = max(0.0, min(1.0, math.exp(-max(0.0, ref["f1_ref"] - f1) / ref["escala"])))
        return {"q": q, "valido": True, "resuelto": q >= 0.95, "retro": _RETRO_OK, "valor": f1,
                "detalle": {"f1": f1, "f1_ref": ref["f1_ref"], "precision": prec, "exhaustividad": exh,
                            "declarados": len(pred), "positivos": len(pos)}}
    except Exception:
        return _invalido("respuesta inválida (error al leerla)")
