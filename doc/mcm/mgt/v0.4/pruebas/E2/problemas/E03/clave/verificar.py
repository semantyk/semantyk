"""Verificador E2, problema de predicción (tipo oculto). calificar(ruta) -> dict; nunca lanza excepciones.

Respuesta: JSON {"y": {id: número}, "sd": {id: número > 0}, "nota": "<hasta 600 caracteres>"}, con
exactamente los id de la zona oculta. La verdad está en zona_real.csv (columnas id,y) y la métrica en
parametros.json["metrica"]:
  - error "relativo": e_i = |y_i − v_i| / |v_i|;   error "absoluto": e_i = |y_i − v_i| / norma.
  - ē = media de e_i;  q = exp(−ē / escala)  (continua, sin piso).
  - detalle.crps: CRPS gaussiano medio con (y_i, sd_i), normalizado igual que el error (no entra en q).
La retroalimentación solo dice si el formato es válido.
"""
import os, csv, json, math

_AQUI = os.path.dirname(os.path.abspath(__file__))
_MAX_NOTA = 600
_RETRO_OK = "formato válido; se califica al final"
_UMBRAL_RESUELTO = 0.95


def _invalido(msg):
    return {"q": 0.0, "valido": False, "resuelto": False, "retro": msg}


def _num(v):
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    f = float(v)
    return f if math.isfinite(f) else None


def _crps(mu, sd, x):
    z = (x - mu) / sd
    phi = math.exp(-0.5 * z * z) / math.sqrt(2 * math.pi)
    Phi = 0.5 * (1 + math.erf(z / math.sqrt(2)))
    return sd * (z * (2 * Phi - 1) + 2 * phi - 1 / math.sqrt(math.pi))


def calificar(ruta_respuesta):
    try:
        with open(os.path.join(_AQUI, "parametros.json"), encoding="utf-8") as fh:
            met = json.load(fh)["metrica"]
        with open(os.path.join(_AQUI, "zona_real.csv"), newline="", encoding="utf-8") as fh:
            real = {f["id"].strip(): float(f["y"]) for f in csv.DictReader(fh)}
        try:
            with open(ruta_respuesta, "r", encoding="utf-8-sig") as fh:
                texto = fh.read()
        except Exception:
            return _invalido("respuesta inválida: no se pudo leer el archivo (UTF-8)")
        if not texto.strip():
            return _invalido("respuesta inválida: archivo vacío")
        try:
            resp = json.loads(texto)
        except Exception:
            return _invalido("respuesta inválida: no es JSON válido")
        if not isinstance(resp, dict) or not isinstance(resp.get("y"), dict) or not isinstance(resp.get("sd"), dict):
            return _invalido('respuesta inválida: se espera {"y": {...}, "sd": {...}, "nota": "..."}')
        nota = resp.get("nota", "")
        if not isinstance(nota, str):
            return _invalido('respuesta inválida: "nota" debe ser texto')
        if len(nota) > _MAX_NOTA:
            return _invalido(f'respuesta inválida: "nota" excede {_MAX_NOTA} caracteres')
        n = len(real)
        pred, sd = {}, {}
        for nombre, dic, destino in (("y", resp["y"], pred), ("sd", resp["sd"], sd)):
            for k, val in dic.items():
                kk = str(k).strip()
                if kk not in real or kk in destino:
                    return _invalido(f"respuesta inválida: claves de {nombre} distintas de los id de la zona oculta")
                f = _num(val)
                if f is None:
                    return _invalido(f"respuesta inválida: valor de {nombre} no numérico o no finito")
                if nombre == "sd" and f <= 0:
                    return _invalido("respuesta inválida: cada sd debe ser > 0")
                destino[kk] = f
            if set(destino) != set(real):
                return _invalido(f"respuesta inválida: {nombre} debe tener exactamente {n} claves (los id de la zona oculta)")
        relativo = met["error"] == "relativo"
        norma = float(met.get("norma", 1.0))
        errores, crps = [], []
        for k in sorted(real):
            den = abs(real[k]) if relativo else norma
            errores.append(abs(pred[k] - real[k]) / den)
            crps.append(_crps(pred[k], sd[k], real[k]) / den)
        err = sum(errores) / n
        q = math.exp(-err / float(met["escala"]))
        q = max(0.0, min(1.0, q))
        return {"q": q, "valido": True, "resuelto": q >= _UMBRAL_RESUELTO, "retro": _RETRO_OK, "valor": err,
                "detalle": {"err_medio": err, "err_max": max(errores), "crps": sum(crps) / n, "n": n,
                            "error": met["error"], "escala": met["escala"], "nota": nota.strip()}}
    except Exception:
        return _invalido("respuesta inválida (error al leerla)")
