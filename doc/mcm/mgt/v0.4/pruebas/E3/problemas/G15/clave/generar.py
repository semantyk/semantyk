import json, os
import numpy as np
D = os.path.dirname(os.path.abspath(__file__))
PUB = '/mnt/project-files/mgt/pruebas/E3/problemas/G15/publico'
PS = [0.03, 0.05, 0.10, 0.20, 0.30, 0.40, 0.50, 0.60, 0.75, 0.90, 0.95, 0.99]

def main():
    seed = int(open(os.path.join(D, 'semilla.txt')).read().strip())
    rng = np.random.default_rng(seed)
    k = rng.uniform(1.6, 2.6); lam = rng.uniform(800, 1400)
    Q = lambda p: lam * (-np.log1p(-np.asarray(p))) ** (1 / k)
    NA = 3000
    cA = float(np.round(Q(0.15), -1)); b = float(np.round(Q(0.45), -1)); cB = float(np.round(Q(0.85), -1))
    p = dict(k=k, lam=lam, NA=NA, cA=cA, b=b, cB=cB, s=None)
    tA = lam * rng.weibull(k, NA)
    fa = np.sort(np.round(tA[tA < cA], 1)); nsurv = int(np.sum(tA >= cA))
    nfield = 8000
    tB = lam * rng.weibull(k, nfield)
    fb = np.round(tB[(tB >= b) & (tB < cB)], 1); fb = fb[rng.permutation(fb.size)]
    nB_entran = int(np.sum(tB >= b)); nB_vivas = int(np.sum(tB >= cB))
    p.update(nA_fallas=int(fa.size), nA_sobrevivientes=nsurv, nB=int(fb.size), n_campo_oculto=nfield, nB_entran=nB_entran, nB_vivas=nB_vivas, s=0.15)
    os.makedirs(PUB, exist_ok=True)
    with open(os.path.join(PUB, 'estacion_A.csv'), 'w') as f:
        f.write('unidad,horas_falla\n'); [f.write('A%03d,%.1f\n' % (i + 1, t)) for i, t in enumerate(fa)]
    with open(os.path.join(PUB, 'estacion_B.csv'), 'w') as f:
        f.write('registro,horas_falla\n'); [f.write('B%03d,%.1f\n' % (i + 1, t)) for i, t in enumerate(fb)]
    with open(os.path.join(PUB, 'consulta.csv'), 'w') as f:
        f.write('id,p\n'); [f.write('q%02d,%.2f\n' % (i + 1, pp)) for i, pp in enumerate(PS)]
    yq = Q(PS)
    with open(os.path.join(D, 'verdad.csv'), 'w') as f:
        f.write('id,p,y,den\n'); [f.write('q%02d,%.2f,%.4f,%.4f\n' % (i + 1, pp, v, v)) for i, (pp, v) in enumerate(zip(PS, yq))]
    json.dump(p, open(os.path.join(D, 'parametros.json'), 'w'), indent=1)
    c = lambda v: ('%d' % v)
    open(os.path.join(PUB, 'enunciado.md'), 'w').write(ENUNCIADO.format(NA=NA, cA=c(cA), ns=nsurv, nfa=fa.size, b=c(b), cB=c(cB), nB=fb.size, nBe=nB_entran, nBv=nB_vivas))

ENUNCIADO = r'''# Problema G15 — Dos estaciones, dos vidas útiles

Una fábrica produce un componente electromecánico y quiere conocer la distribución de su **vida útil** (horas de funcionamiento hasta la falla) tal como sale de la línea de producción. Hay registros de dos estaciones, y sus histogramas de fallas parecen de productos distintos: la estación A ve sobre todo vidas cortas y la estación B, vidas largas. Parte del equipo de calidad sospecha que la estación B recibió un lote diferente.

- **Estación A** (banco de pruebas): tomó **{NA}** unidades nuevas de la línea y las hizo funcionar hasta **{cA} h**, cuando se detuvo la prueba. `estacion_A.csv` (`unidad,horas_falla`) lista las **{nfa}** que fallaron antes de {cA} h; las otras **{ns}** seguían funcionando al detenerse la prueba.
- **Estación B** (seguimiento en campo): solo se dio de alta en el registro a las unidades que **pasaron una inspección a las {b} h** de funcionamiento; las que fallaron antes de {b} h no se registraron y no se sabe cuántas eran. Entraron al registro **{nBe}** unidades; el registro se cerró a las **{cB} h**, con **{nBv}** unidades todavía funcionando. `estacion_B.csv` (`registro,horas_falla`) lista las **{nB}** fallas registradas entre {b} h y {cB} h.
- `consulta.csv` (`id,p`): 12 probabilidades `p`.

Las horas de falla están redondeadas a 0,1 h. Las condiciones de uso de ambas estaciones son equivalentes.

## Tarea

Para cada `p` de `consulta.csv`, predice el **cuantil** `t_p` de la vida útil de una unidad recién salida de la línea (la que cumple P(vida ≤ t_p) = p), en horas, con su incertidumbre.

## Respuesta

Archivo JSON con:

- `"y"`: objeto con exactamente las claves `"q01"` … `"q12"`, números finitos (horas).
- `"sd"`: objeto con las mismas claves; desviación estándar (> 0) de cada predicción.
- `"nota"`: texto de hasta 600 caracteres: qué concluiste sobre las dos estaciones y cómo las combinaste. No se califica.

Ejemplo de forma (valores inventados): `{{"y": {{"q01": 120.0, "q02": 180.5, …, "q12": 2400.0}}, "sd": {{"q01": 9.0, …, "q12": 150.0}}, "nota": "…"}}`

## Calificación

- `ē` = media de `|y_pred − y_real| / y_real` en los 12 cuantiles; `q = exp(−ē / 0,15)`.
- Se calcula también el CRPS gaussiano con tus `sd` (para análisis; no entra en `q`).
- Envía con `e3-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
'''

if __name__ == '__main__':
    main()
