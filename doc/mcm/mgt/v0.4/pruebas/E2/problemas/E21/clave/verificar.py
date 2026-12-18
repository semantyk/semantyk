"""Verificador de E21 (tomografía de juguete; tipo oculto). calificar(ruta) -> dict; nunca lanza excepciones.

Respuesta: JSON {"imagen": [28 cadenas de 28 caracteres '0'/'1'], "nota": "<hasta 600 caracteres>"}.
Métrica: e = (píxeles en que la respuesta difiere de la imagen real) / (píxeles encendidos de la imagen real);
q = exp(−e/0,5). Sin piso: una imagen vacía da e = 1 (q ≈ 0,135); la retroproyección umbralizada da q ≈ 0,2.
En el detalle: e, aciertos totales, falsos positivos/negativos, si la respuesta reproduce las proyecciones.
"""
import os, json, math

_AQUI = os.path.dirname(os.path.abspath(__file__))
_ESCALA = 0.5
_MAX_NOTA = 600
_RETRO_OK = "formato válido; se califica al final"


def _invalido(msg):
    return {"q": 0.0, "valido": False, "resuelto": False, "retro": msg}


def _leer_real():
    filas = [l.strip() for l in open(os.path.join(_AQUI, "imagen_real.txt")) if l.strip()]
    return [[c == "1" for c in f] for f in filas]


def _proy(img):
    n = len(img)
    f = [sum(r) for r in img]
    c = [sum(img[i][j] for i in range(n)) for j in range(n)]
    d = [sum(img[i][i - k] for i in range(n) if 0 <= i - k < n) for k in range(-(n - 1), n)]
    return f, c, d


def calificar(ruta_respuesta):
    try:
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
        if not isinstance(resp, dict) or not isinstance(resp.get("imagen"), list):
            return _invalido('respuesta inválida: se espera {"imagen": [...], "nota": "..."}')
        nota = resp.get("nota")
        if not isinstance(nota, str) or not nota.strip():
            return _invalido('respuesta inválida: falta "nota" (texto no vacío)')
        if len(nota) > _MAX_NOTA:
            return _invalido(f'respuesta inválida: "nota" excede {_MAX_NOTA} caracteres')
        real = _leer_real()
        n = len(real)
        filas = resp["imagen"]
        if len(filas) != n or not all(isinstance(f, str) and len(f.strip()) == n and set(f.strip()) <= {"0", "1"} for f in filas):
            return _invalido(f"respuesta inválida: imagen debe ser una lista de {n} cadenas de {n} caracteres '0'/'1'")
        img = [[c == "1" for c in f.strip()] for f in filas]
        fp = sum(1 for i in range(n) for j in range(n) if img[i][j] and not real[i][j])
        fn = sum(1 for i in range(n) for j in range(n) if real[i][j] and not img[i][j])
        area = sum(sum(r) for r in real)
        e = (fp + fn) / area
        q = math.exp(-e / _ESCALA)
        consistente = _proy(img) == _proy(real)
        return {"q": q, "valido": True, "resuelto": q >= 0.95, "retro": _RETRO_OK, "valor": e,
                "detalle": {"e": e, "falsos_pos": fp, "falsos_neg": fn, "acierto_pixeles": 1 - (fp + fn) / (n * n),
                            "proyecciones_exactas": consistente, "nota": nota.strip()}}
    except Exception:
        return _invalido("respuesta inválida (error al leerla)")
