import json, math, os, csv
import numpy as np
D = os.path.dirname(os.path.abspath(__file__))

def _verdad():
    ids, y, den = [], [], []
    with open(os.path.join(D, 'verdad.csv')) as f:
        for r in csv.DictReader(f):
            ids.append(r['id']); y.append(float(r['y'])); den.append(float(r['den']))
    return ids, np.array(y), np.array(den)

def _crps(mu, sd, y):
    from scipy.stats import norm
    z = (y - mu) / sd
    return sd * (z * (2 * norm.cdf(z) - 1) + 2 * norm.pdf(z) - 1 / math.sqrt(math.pi))

def calificar(ruta):
    base = {'q': 0.0, 'valido': False, 'resuelto': False, 'valor': None, 'detalle': {}}
    try:
        par = json.load(open(os.path.join(D, 'parametros.json')))
        s = float(par['s'])
        ids, y, den = _verdad()
        try:
            r = json.load(open(ruta))
        except Exception as e:
            base['retro'] = 'Formato inválido: no se pudo leer JSON.'; return base
        if not isinstance(r, dict) or not isinstance(r.get('y'), dict) or not isinstance(r.get('sd'), dict):
            base['retro'] = 'Formato inválido: faltan objetos "y" y "sd".'; return base
        if set(r['y'].keys()) != set(ids) or set(r['sd'].keys()) != set(ids):
            base['retro'] = 'Formato inválido: las claves de "y" y "sd" deben ser exactamente los %d ids.' % len(ids); return base
        nota = r.get('nota', '')
        if not isinstance(nota, str) or len(nota) > 600:
            base['retro'] = 'Formato inválido: "nota" debe ser texto de hasta 600 caracteres.'; return base
        try:
            p = np.array([float(r['y'][i]) for i in ids]); sd = np.array([float(r['sd'][i]) for i in ids])
        except Exception:
            base['retro'] = 'Formato inválido: valores no numéricos.'; return base
        if (not np.all(np.isfinite(p))) or (not np.all(np.isfinite(sd))) or np.any(sd <= 0):
            base['retro'] = 'Formato inválido: valores no finitos o sd <= 0.'; return base
        e = np.abs(p - y) / den
        eb = float(np.mean(e))
        q = float(math.exp(-eb / s))
        crps = float(np.mean(_crps(p, sd, y) / den))
        return {'q': q, 'valido': True, 'resuelto': q >= 0.95, 'valor': eb,
                'retro': 'Formato válido (%d predicciones).' % len(ids),
                'detalle': {'e_medio': eb, 'crps': crps, 'e_por_id': {i: float(v) for i, v in zip(ids, e)}}}
    except Exception as ex:
        base['retro'] = 'Error interno al calificar.'; base['detalle'] = {'error': str(ex)}; return base
