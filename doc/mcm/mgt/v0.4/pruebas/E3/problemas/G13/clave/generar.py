import json, os, csv
import numpy as np
D = os.path.dirname(os.path.abspath(__file__))
PUB = '/mnt/project-files/mgt/pruebas/E3/problemas/G13/publico'

def T_true(t, p):
    """Temperatura verdadera (modelo de primer orden con pérdidas lineales)."""
    Ta, tau, G, P1, P2, t1, t2 = p['Ta'], p['tau'], p['G'], p['P1'], p['P2'], p['t1'], p['t2']
    t = np.asarray(t, float)
    R1 = G * P1 * (1 - np.exp(-np.minimum(t, t1) / tau))
    out = np.where(t <= t1, R1, 0.0)
    Rt1 = G * P1 * (1 - np.exp(-t1 / tau))
    R2 = Rt1 * np.exp(-(np.minimum(t, t2) - t1) / tau)
    out = np.where((t > t1) & (t <= t2), R2, out)
    Rt2 = Rt1 * np.exp(-(t2 - t1) / tau)
    R3 = Rt2 * np.exp(-(t - t2) / tau) + G * P2 * (1 - np.exp(-(t - t2) / tau))
    out = np.where(t > t2, R3, out)
    return Ta + out

def main():
    seed = int(open(os.path.join(D, 'semilla.txt')).read().strip())
    rng = np.random.default_rng(seed)
    eta = rng.uniform(0.6, 0.85); k = rng.uniform(1.2, 2.0)
    p = dict(Ta=round(20 + rng.uniform(0, 4), 2), tau=rng.uniform(7, 11), G=eta / k,
             P1=round(rng.uniform(30, 45), 1), P2=round(rng.uniform(15, 25), 1), t1=15.0, t2=35.0,
             eta=eta, k=k, a=rng.uniform(-2, 2), b=1 + rng.choice([-1, 1]) * rng.uniform(0.12, 0.25),
             tau_s=rng.uniform(1.5, 3.0), sA=0.03, sB=0.04, s=0.06)
    tA = np.round(np.arange(0.25, 15.001, 0.25), 2)
    A = p['a'] + p['b'] * T_true(tA, p) + rng.normal(0, p['sA'], tA.size)
    # sensor B con retardo de primer orden, arranca en Ta en t1
    dt = 0.002; tt = np.arange(p['t1'], p['t2'] + 1e-9, dt); Tt = T_true(tt, p)
    y = np.empty_like(tt); y[0] = p['Ta']
    for i in range(1, tt.size):
        al = dt / p['tau_s']
        y[i] = y[i - 1] + al * (0.5 * (Tt[i] + Tt[i - 1]) - y[i - 1]) / (1 + 0.5 * al)
    tB = np.round(np.arange(p['t1'] + 0.5, p['t2'] + 1e-9, 0.5), 2)
    B = np.interp(tB, tt, y) + rng.normal(0, p['sB'], tB.size)
    dts = [0.5, 1, 2, 3, 5, 8, 12, 18, 26, 40, 60]
    tz = np.array([p['t2'] + d for d in dts])
    Tz = T_true(tz, p)
    os.makedirs(PUB, exist_ok=True)
    with open(os.path.join(PUB, 'termometro_A.csv'), 'w') as f:
        f.write('t_min,lectura\n'); [f.write('%.2f,%.3f\n' % (a, b)) for a, b in zip(tA, A)]
    with open(os.path.join(PUB, 'sensor_B.csv'), 'w') as f:
        f.write('t_min,lectura_C\n'); [f.write('%.2f,%.3f\n' % (a, b)) for a, b in zip(tB, B)]
    with open(os.path.join(PUB, 'consulta.csv'), 'w') as f:
        f.write('id,t_min\n'); [f.write('c%02d,%.2f\n' % (i + 1, t)) for i, t in enumerate(tz)]
    with open(os.path.join(D, 'verdad.csv'), 'w') as f:
        f.write('id,t_min,y,den\n')
        [f.write('c%02d,%.2f,%.6f,%.6f\n' % (i + 1, t, v, v - p['Ta'])) for i, (t, v) in enumerate(zip(tz, Tz))]
    json.dump(p, open(os.path.join(D, 'parametros.json'), 'w'), indent=1)
    c = lambda v, d: ('%.*f' % (d, v)).replace('.', ',')
    open(os.path.join(PUB, 'enunciado.md'), 'w').write(ENUNCIADO.format(Ta=c(p['Ta'], 2), P1=c(p['P1'], 1), P2=c(p['P2'], 1)))

ENUNCIADO = r'''# Problema G13 — Un calorímetro, dos instrumentos

Un bloque metálico dentro de un calorímetro imperfecto se calienta con una resistencia eléctrica. La sala está a temperatura ambiente constante **T_amb = {Ta} °C** (medida con exactitud); al inicio (t = 0) el bloque está en equilibrio con la sala.

Protocolo (tiempos exactos, en minutos):

| Fase | Intervalo | Potencia eléctrica nominal |
| --- | --- | --- |
| 1 | 0 ≤ t ≤ 15 | {P1} W |
| 2 | 15 < t ≤ 35 | 0 W (resistencia apagada) |
| 3 | t > 35 | {P2} W |

No toda la potencia eléctrica llega al bloque, y el calorímetro pierde calor hacia la sala; ni la fracción útil ni la forma de las pérdidas se conocen.

Datos:

- `termometro_A.csv` (`t_min,lectura`): termopar pegado al bloque, solo durante la fase 1, cada 0,25 min. Su respuesta es rápida y su lectura es **lineal en la temperatura**, pero su **cero y su ganancia no están calibrados** (no se conocen). Ruido ≈ 0,03.
- `sensor_B.csv` (`t_min,lectura_C`): pirómetro calibrado en °C, solo durante la fase 2, cada 0,5 min. Su escala es correcta, pero tiene un **tiempo de respuesta finito** (no especificado); antes de t = 15 apuntaba a la pared de la sala. Ruido ≈ 0,04 °C.
- `consulta.csv` (`id,t_min`): 11 instantes de la fase 3, sin mediciones.

## Tarea

Predice la temperatura **verdadera** del bloque (°C) en los 11 instantes de `consulta.csv`, con su incertidumbre.

## Respuesta

Archivo JSON con:

- `"y"`: objeto con exactamente las claves `"c01"` … `"c11"`, números finitos (°C).
- `"sd"`: objeto con las mismas claves; desviación estándar (> 0) de cada predicción.
- `"nota"`: texto de hasta 600 caracteres sobre cómo reconciliaste los instrumentos. No se califica.

Ejemplo de forma (valores inventados): `{{"y": {{"c01": 40.1, "c02": 41.7, …, "c11": 55.0}}, "sd": {{"c01": 0.2, …, "c11": 0.9}}, "nota": "…"}}`

## Calificación

- `ē` = media de `|y_pred − y_real| / (y_real − T_amb)` en los 11 instantes; `q = exp(−ē / 0,06)`.
- Se calcula también el CRPS gaussiano con tus `sd` (para análisis; no entra en `q`).
- Envía con `e3-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
'''

if __name__ == '__main__':
    main()
