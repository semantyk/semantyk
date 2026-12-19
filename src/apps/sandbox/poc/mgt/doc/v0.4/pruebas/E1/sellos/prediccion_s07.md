# E1 · Sondeo S07 · predicción sellada

2026-12-15, 09:15 UTC. Exploratorio: no cuenta como evidencia del MGT, solo genera hipótesis para E2.

## Por qué existe
En M07 los 9 resolutores (3 por brazo) cayeron en la misma trampa: unieron las dos fuentes con una curva de cruce genérica ajustada a ambas y concluyeron que la fuente B no tenía sesgo (tenía 19 %). El MGT v0.6 no lo evitó: su paso de verificación (FF-01, recuperar A y B en su terreno) se cumple con cualquier ajuste conjunto flexible. Hipótesis: falta exigir predicción cruzada y contar grados de libertad.

## Diseño
S07: instancia nueva del generador de M07 (parámetros nuevos, sesgo de B nuevo). Brazos: control, MGT v0.6 y MGT v0.6 con la adenda (brazos/mgt_adenda.md), 2 réplicas cada uno = 6 corridas. La adenda se escribió después de ver la falla de M07: el sondeo mide si la regla es aplicable y corrige esta falla, no si es general.

## Predicción
- Control y MGT v0.6: q = 0 en las 4 corridas (misma trampa).
- MGT con adenda: q ≥ 0,5 en al menos 1 de 2 corridas.
- Si la adenda saca q = 0 en las dos, la hipótesis queda refutada para esta regla.
