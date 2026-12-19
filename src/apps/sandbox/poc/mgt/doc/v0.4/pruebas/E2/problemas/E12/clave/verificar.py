"""Verificador del problema E12 (tipo oculto). calificar(ruta) -> dict; nunca lanza excepciones.

Respuesta: CSV id_a,id_b (uno a uno). Métrica: F1 de pares; q = exp(-(1-F1)/0.20).
"""
import os, csv, io, math

_AQUI = os.path.dirname(os.path.abspath(__file__))
_S = 0.20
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
        with open(os.path.join(_AQUI, "pares_real.csv"), newline="") as fh:
            real = {(f["id_a"], f["id_b"]) for f in csv.DictReader(fh)}
        with open(os.path.join(_AQUI, "mapa_registros.csv"), newline="") as fh:
            ids = {f["id"] for f in csv.DictReader(fh)}
        try:
            filas = [f for f in csv.reader(io.StringIO(texto)) if any(c.strip() for c in f)]
        except Exception:
            return _invalido("respuesta inválida: no es CSV legible")
        if [c.strip().lower() for c in filas[0][:2]] != ["id_a", "id_b"]:
            return _invalido("respuesta inválida: el encabezado debe ser id_a,id_b")
        pred, va, vb = set(), set(), set()
        for f in filas[1:]:
            if len(f) < 2:
                return _invalido("respuesta inválida: fila con menos de 2 columnas")
            a, b = f[0].strip().lower(), f[1].strip().lower()
            if not a.startswith("a") or not b.startswith("b") or a not in ids or b not in ids:
                return _invalido(f"respuesta inválida: identificador desconocido ({f[0].strip()},{f[1].strip()})")
            if a in va or b in vb:
                return _invalido(f"respuesta inválida: identificador repetido ({a},{b}); la correspondencia es uno a uno")
            va.add(a); vb.add(b); pred.add((a, b))
        tp = len(pred & real)
        prec = tp / len(pred) if pred else 0.0
        exh = tp / len(real) if real else 0.0
        f1 = 2 * prec * exh / (prec + exh) if prec + exh > 0 else 0.0
        q = max(0.0, min(1.0, math.exp(-(1 - f1) / _S)))
        return {"q": q, "valido": True, "resuelto": q >= 0.95, "retro": _RETRO_OK, "valor": f1,
                "detalle": {"f1": f1, "precision": prec, "exhaustividad": exh, "correctos": tp,
                            "declarados": len(pred), "verdaderos": len(real)}}
    except Exception:
        return _invalido("respuesta inválida (error al leerla)")
