"""Verificador del problema E11 (tipo oculto). calificar(ruta) -> dict; nunca lanza excepciones.

Respuesta: CSV con encabezado a,b,relacion. Pares ausentes = disjunta.
Métrica: F1 sobre pares no disjuntos (acierto = etiqueta exacta). q = F1.
"""
import os, csv, io, unicodedata

_AQUI = os.path.dirname(os.path.abspath(__file__))
_REL = {"equivalente", "mas_amplia", "mas_estrecha", "solapada", "disjunta"}
_RETRO_OK = "formato válido; se califica al final"


def _invalido(msg):
    return {"q": 0.0, "valido": False, "resuelto": False, "retro": msg}


def _norm(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().strip().lower()
    return s.replace(" ", "_").replace("-", "_")


def _cargar_real():
    with open(os.path.join(_AQUI, "relaciones_real.csv"), newline="") as fh:
        return {(f["a"], f["b"]): f["relacion"] for f in csv.DictReader(fh)}


def calificar(ruta_respuesta):
    try:
        try:
            with open(ruta_respuesta, "r", encoding="utf-8-sig") as fh:
                texto = fh.read()
        except Exception:
            return _invalido("respuesta inválida: no se pudo leer el archivo (UTF-8)")
        if not texto.strip():
            return _invalido("respuesta inválida: archivo vacío")
        real = _cargar_real()
        codA = {a for a, _ in real}; codB = {b for _, b in real}
        try:
            lector = csv.reader(io.StringIO(texto))
            filas = [f for f in lector if any(c.strip() for c in f)]
        except Exception:
            return _invalido("respuesta inválida: no es CSV legible")
        if not filas:
            return _invalido("respuesta inválida: archivo vacío")
        enc = [_norm(c) for c in filas[0]]
        if enc[:3] != ["a", "b", "relacion"]:
            return _invalido("respuesta inválida: el encabezado debe ser a,b,relacion")
        pred = {}
        for f in filas[1:]:
            if len(f) < 3:
                return _invalido("respuesta inválida: fila con menos de 3 columnas")
            a, b, r = f[0].strip().upper(), f[1].strip().upper(), _norm(f[2])
            if a not in codA or b not in codB:
                return _invalido(f"respuesta inválida: código desconocido ({a},{b})")
            if r not in _REL:
                return _invalido(f"respuesta inválida: relación desconocida '{f[2].strip()}'")
            if (a, b) in pred:
                return _invalido(f"respuesta inválida: par repetido ({a},{b})")
            pred[(a, b)] = r
        pos_real = {k for k, v in real.items() if v != "disjunta"}
        pos_pred = {k for k, v in pred.items() if v != "disjunta"}
        aciertos = sum(1 for k in pos_pred if real[k] == pred[k])
        prec = aciertos / len(pos_pred) if pos_pred else 0.0
        exh = aciertos / len(pos_real) if pos_real else 0.0
        f1 = 2 * prec * exh / (prec + exh) if prec + exh > 0 else 0.0
        q = max(0.0, min(1.0, f1))
        conf = {}
        for k in set(pos_real) | set(pos_pred):
            par = f"{real[k]}->{pred.get(k, 'disjunta')}"
            conf[par] = conf.get(par, 0) + 1
        return {"q": q, "valido": True, "resuelto": q >= 0.95, "retro": _RETRO_OK, "valor": f1,
                "detalle": {"f1": f1, "precision": prec, "exhaustividad": exh, "aciertos": aciertos,
                            "n_pred_pos": len(pos_pred), "n_real_pos": len(pos_real), "confusion": conf}}
    except Exception:
        return _invalido("respuesta inválida (error al leerla)")
