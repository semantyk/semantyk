"""E5: lectura de respuestas y análisis de unidades (público; no contiene claves)."""
import re, json
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations
BASES = ["M", "L", "T", "K"]
FUNCS = {"exp": sp.exp, "log": sp.log, "sqrt": sp.sqrt, "sin": sp.sin, "cos": sp.cos, "tan": sp.tan,
         "tanh": sp.tanh, "sinh": sp.sinh, "cosh": sp.cosh, "atan": sp.atan, "Abs": sp.Abs}
CONSTS = {"pi": sp.pi, "E": sp.E}
TOK = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")

def unidad(s):
    """'M L^2 T^-2' -> dict. '1' o '' -> adimensional."""
    d = {b: 0.0 for b in BASES}
    s = (s or "").replace("·", " ").replace("*", " ").strip()
    if s in ("", "1", "adimensional"): return d
    for t in s.split():
        m = re.fullmatch(r"([MLTK])(?:\^?\(?(-?\d+(?:[./]\d+)?)\)?)?", t)
        if not m: raise ValueError(f"unidad no reconocida: '{t}' (usa M, L, T, K con exponentes, p. ej. 'M L^2 T^-2')")
        e = m.group(2) or "1"
        d[m.group(1)] += float(sp.Rational(e)) if "/" in e else float(e)
    return d

def fmt(d):
    p = [f"{b}" if abs(d[b]-1) < 1e-9 else f"{b}^{d[b]:g}" for b in BASES if abs(d[b]) > 1e-9]
    return " ".join(p) or "1"

def leer(resp, variables):
    """resp: dict con 'expresion' y opcional 'constantes' {nombre: {'valor': x, 'unidad': '...'}}.
    variables: {nombre: unidad}. Devuelve (expr sympy, símbolos, unidades, valores de constantes)."""
    if not isinstance(resp, dict) or not isinstance(resp.get("expresion"), str): raise ValueError("falta 'expresion' (texto)")
    s = resp["expresion"]
    if len(s) > 2000: raise ValueError("expresión de más de 2000 caracteres")
    if not re.fullmatch(r"[A-Za-z0-9_+\-*/(). ,eE]*", s): raise ValueError("caracteres no permitidos en la expresión")
    cs = resp.get("constantes") or {}
    if not isinstance(cs, dict): raise ValueError("'constantes' debe ser un objeto")
    uni, vals, loc = {}, {}, {}
    for n, u in variables.items(): loc[n] = sp.Symbol(n); uni[n] = unidad(u)
    for n, c in cs.items():
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", n) or n in variables or n in FUNCS or n in CONSTS: raise ValueError(f"nombre de constante no válido: {n}")
        if isinstance(c, (int, float)): c = {"valor": c}
        if not isinstance(c, dict) or not isinstance(c.get("valor"), (int, float)): raise ValueError(f"la constante {n} necesita 'valor' numérico")
        loc[n] = sp.Symbol(n); uni[n] = unidad(c.get("unidad", "1")); vals[n] = float(c["valor"])
    for t in TOK.findall(re.sub(r"\d+\.?\d*[eE][+-]?\d+", "0", s)):
        if t not in loc and t not in FUNCS and t not in CONSTS: raise ValueError(f"nombre desconocido en la expresión: {t}")
    g = {"__builtins__": {}, **FUNCS, **CONSTS, "Integer": sp.Integer, "Float": sp.Float, "Rational": sp.Rational, "Symbol": sp.Symbol}
    e = parse_expr(s, local_dict=loc, global_dict=g, transformations=standard_transformations, evaluate=True)
    return e, loc, uni, vals

def dims(e, uni):
    """Unidades de una expresión. Devuelve (dict, lista de problemas)."""
    prob = []
    def z(): return {b: 0.0 for b in BASES}
    def adim(d): return all(abs(v) < 1e-9 for v in d.values())
    def rec(x):
        if x.is_Number or x in (sp.pi, sp.E): return z()
        if x.is_Symbol: return dict(uni.get(str(x), z()))
        if x.is_Add:
            ds = [rec(a) for a in x.args]
            for d in ds[1:]:
                if any(abs(d[b]-ds[0][b]) > 1e-9 for b in BASES): prob.append(f"suma de unidades distintas: {fmt(ds[0])} + {fmt(d)} en '{x}'"); break
            return ds[0]
        if x.is_Mul:
            r = z()
            for a in x.args:
                d = rec(a)
                for b in BASES: r[b] += d[b]
            return r
        if x.is_Pow:
            db, de = rec(x.base), rec(x.exp)
            if x.exp.is_Number: return {b: db[b]*float(x.exp) for b in BASES}
            if not adim(db) or not adim(de): prob.append(f"potencia con exponente no numérico sobre algo con unidades: '{x}'")
            return z()
        if isinstance(x, sp.Abs): return rec(x.args[0])
        if isinstance(x, sp.Function) or x.is_Function:
            for a in x.args:
                d = rec(a)
                if not adim(d): prob.append(f"{x.func.__name__} de algo con unidades ({fmt(d)}): '{x}'")
            return z()
        prob.append(f"no sé las unidades de '{x}'"); return z()
    return rec(e), prob

def evaluar(e, loc, vals, datos):
    """datos: dict nombre -> array numpy. Devuelve array."""
    import numpy as np
    e2 = e.subs({loc[n]: v for n, v in vals.items()})
    syms = [loc[n] for n in datos if n in loc]
    f = sp.lambdify(syms, e2, modules="numpy")
    with np.errstate(all="ignore"):
        y = f(*[datos[str(s)] for s in syms])
    return np.broadcast_to(np.asarray(y, dtype=float), next(iter(datos.values())).shape).astype(float)
