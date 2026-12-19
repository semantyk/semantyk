import json, os, math, csv
D = os.path.dirname(os.path.abspath(__file__))

def calificar(ruta):
    base = {'q': 0.0, 'valido': False, 'resuelto': False, 'valor': None, 'detalle': {}}
    try:
        par = json.load(open(os.path.join(D, 'parametros.json'))); s = float(par['s'])
        nodos = {'T%02d' % (i + 1) for i in range(par['n'])}
        with open(os.path.join(D, 'aristas_reales.csv')) as f:
            V = {(r['requisito'], r['tarea']) for r in csv.DictReader(f)}
        try:
            r = json.load(open(ruta))
        except Exception:
            base['retro'] = 'Formato inválido: no se pudo leer JSON.'; return base
        if not isinstance(r, dict) or not isinstance(r.get('aristas'), list):
            base['retro'] = 'Formato inválido: falta la lista "aristas".'; return base
        nota = r.get('nota', '')
        if not isinstance(nota, str) or len(nota) > 600:
            base['retro'] = 'Formato inválido: "nota" debe ser texto de hasta 600 caracteres.'; return base
        P = set()
        for a in r['aristas']:
            if not (isinstance(a, list) and len(a) == 2 and all(isinstance(x, str) for x in a)) or a[0] not in nodos or a[1] not in nodos or a[0] == a[1]:
                base['retro'] = 'Formato inválido: cada arista debe ser ["Txx","Tyy"] con tareas existentes y distintas.'; return base
            P.add((a[0], a[1]))
        if len(P) > 400:
            base['retro'] = 'Formato inválido: más de 400 aristas.'; return base
        tp = len(P & V); fp = len(P - V); fn = len(V - P)
        err = (fp + fn) / len(V)
        q = math.exp(-err / s)
        f1 = 2 * tp / max(1, 2 * tp + fp + fn)
        return {'q': q, 'valido': True, 'resuelto': q >= 0.95, 'valor': err,
                'retro': 'Formato válido (%d aristas distintas).' % len(P),
                'detalle': {'tp': tp, 'fp': fp, 'fn': fn, 'f1': f1, 'error': err}}
    except Exception as ex:
        base['retro'] = 'Error interno al calificar.'; base['detalle'] = {'error': str(ex)}; return base
