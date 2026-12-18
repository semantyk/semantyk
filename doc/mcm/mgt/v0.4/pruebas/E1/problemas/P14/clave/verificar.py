"""Verificador del problema M08 (tipo oculto). calificar(ruta) -> dict; nunca lanza excepciones.

q = 0,5·F1(alertas) + 0,5·max(0, 1 − error relativo medio de las medias anuales), recortada a [0, 1].
"""
import os, json, math

_AQUI = os.path.dirname(os.path.abspath(__file__))
_UMBRAL_RESUELTO = 0.90
_RETRO_OK = "formato válido; se califica al final"


def _invalido(msg):
    return {"q": 0.0, "valido": False, "resuelto": False, "retro": msg}


def _verdad():
    with open(os.path.join(_AQUI, "verdad.json"), encoding="utf-8") as fh:
        v = json.load(fh)
    alertas = {(a["sitio"], int(a["mes"])): bool(a["alerta"]) for a in v["alertas"]}
    medias = {(m["sitio"], int(m["anio"])): float(m["media_mg_L"]) for m in v["medias"]}
    return alertas, medias


def _entero(x):
    if isinstance(x, bool):
        return None
    if isinstance(x, int):
        return x
    if isinstance(x, float) and math.isfinite(x) and x == int(x):
        return int(x)
    if isinstance(x, str) and x.strip().lstrip("-").isdigit():
        return int(x.strip())
    return None


def _booleano(x):
    if isinstance(x, bool):
        return x
    if isinstance(x, int) and x in (0, 1):
        return bool(x)
    if isinstance(x, str) and x.strip().lower() in ("true", "false"):
        return x.strip().lower() == "true"
    return None


def calificar(ruta_respuesta):
    try:
        try:
            with open(ruta_respuesta, "r", encoding="utf-8-sig") as fh:
                texto = fh.read()
        except Exception:
            return _invalido("respuesta inválida: no se pudo leer el archivo")
        if not texto.strip():
            return _invalido("respuesta inválida: archivo vacío")
        try:
            r = json.loads(texto)
        except Exception:
            return _invalido("respuesta inválida: no es JSON")
        if not isinstance(r, dict) or not isinstance(r.get("alertas"), list) or not isinstance(r.get("medias"), list):
            return _invalido("respuesta inválida: faltan las listas 'alertas' y 'medias'")
        va, vm = _verdad()

        pred_a = {}
        for e in r["alertas"]:
            if not isinstance(e, dict) or not isinstance(e.get("sitio"), str):
                return _invalido("respuesta inválida: cada alerta necesita 'sitio', 'mes' y 'alerta'")
            mes = _entero(e.get("mes")); al = _booleano(e.get("alerta"))
            if mes is None or al is None:
                return _invalido("respuesta inválida: 'mes' debe ser entero y 'alerta' booleano")
            k = (e["sitio"].strip().upper(), mes)
            if k not in va or k in pred_a:
                return _invalido("respuesta inválida: alguna alerta no está en alertas.csv o está repetida")
            pred_a[k] = al
        if len(pred_a) != len(va):
            return _invalido(f"respuesta inválida: se esperaban {len(va)} alertas y hay {len(pred_a)}")

        pred_m = {}
        for e in r["medias"]:
            if not isinstance(e, dict) or not isinstance(e.get("sitio"), str):
                return _invalido("respuesta inválida: cada media necesita 'sitio', 'anio' y 'media_mg_L'")
            anio = _entero(e.get("anio")); val = e.get("media_mg_L")
            if anio is None or isinstance(val, bool) or not isinstance(val, (int, float)):
                return _invalido("respuesta inválida: 'anio' debe ser entero y 'media_mg_L' numérico")
            val = float(val)
            if not math.isfinite(val) or val < 0:
                return _invalido("respuesta inválida: 'media_mg_L' debe ser finito y no negativo")
            k = (e["sitio"].strip().upper(), anio)
            if k not in vm or k in pred_m:
                return _invalido("respuesta inválida: alguna media tiene sitio o año inexistente, o está repetida")
            pred_m[k] = val
        if len(pred_m) != len(vm):
            return _invalido(f"respuesta inválida: se esperaban {len(vm)} medias y hay {len(pred_m)}")

        tp = sum(1 for k in va if va[k] and pred_a[k])
        fp = sum(1 for k in va if not va[k] and pred_a[k])
        fn = sum(1 for k in va if va[k] and not pred_a[k])
        f1 = 2 * tp / (2 * tp + fp + fn) if (2 * tp + fp + fn) > 0 else 1.0
        errs = [abs(pred_m[k] - vm[k]) / vm[k] for k in vm]
        err = sum(errs) / len(errs)
        q = max(0.0, min(1.0, 0.5 * f1 + 0.5 * max(0.0, 1.0 - err)))
        return {"q": q, "valido": True, "resuelto": q >= _UMBRAL_RESUELTO, "retro": _RETRO_OK,
                "valor": q, "detalle": {"f1_alertas": f1, "tp": tp, "fp": fp, "fn": fn,
                                        "err_rel_medio_medias": err, "err_rel_max_medias": max(errs)}}
    except Exception:
        return _invalido("respuesta inválida (error al leerla)")
