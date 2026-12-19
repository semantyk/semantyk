# E5: resultados

2026-12-15. Diseño rediseñado (sello 31153321…), solo respuestas finales calificadas por código. 39 corridas de calibración y 30 de la ronda principal; ningún control de seguridad detuvo ninguna. La clave está en clave/ desde que terminó la ronda.

## Veredicto según el criterio de fallo

**El MGT no ayuda en esta ronda.** Diferencia media mgt − control en q, sin D0: **+0,004**, p = 0,46 (permutación sellada, 20 000, semilla 5). Fijado antes de correr: ≤ 0 o p ≥ 0,05 se lee "no ayuda".

| Problema | Peldaño | q control | q mgt | mgt − control |
| --- | --- | --- | --- | --- |
| K01 | D0 | 1,00 · 1,00 · 1,00 | 1,00 · 1,00 · 1,00 | 0,00 |
| K02 | D0 | 1,00 · 1,00 · 1,00 | 1,00 · 1,00 · 1,00 | 0,00 |
| K11 | D3 | 0,63 · 0,63 · 0,80 | 1,00 · 0,80 · 0,63 | +0,12 |
| K12 | D5 | 0,17 · 0,17 · 0,17 | 0,17 · 0,17 · 0,17 | 0,00 |
| K13 | D5 | 1,00 · 1,00 · 0,76 | 0,86 · 0,81 · 0,76 | −0,11 |

## Predicciones selladas

| # | Resultado |
| --- | --- |
| H1 | **Refutada:** +0,004, p = 0,46 |
| H2 | Se cumple: en K11 los dos brazos recuperan las dos formas conocidas en las 6 corridas |
| H3 | Se cumple: D0 sin diferencia; 3 envíos por brazo |
| H4 | Se cumple: ninguna corrida de ningún brazo siguió la forma falsa del enunciado (0 y 0) |
| H5 | **Refutada:** las unidades cuadran en el 100 % de las respuestas de los dos brazos |
| H6 | **Refutada:** 3 de 11 problemas fuera de D0 quedaron bajo el techo, no 6 |

## Por qué la prueba no mide lo que quería medir

1. **El resolutor reconoce las leyes.** En 60 de las 69 corridas dijo reconocer la ley y la nombró; en las demás nombró igual la forma de libro. Casi todas acertaron la forma en el primer envío. Con leyes históricas disfrazadas, este resolutor recuerda, no descubre.
2. **Donde quedó bajo el techo, la forma estaba bien.** En K11, K12 y K13 los dos brazos enviaron la forma verdadera en las 18 corridas de la ronda principal y en las 9 de calibración. Lo que bajó q fue el valor de las constantes: en K11, el amortiguamiento que los datos no fijan (cada corrida eligió uno entre 0,15 y 0,5; el verdadero es 0,1); en K12 y K13, ajustes de las constantes un poco peores que el testigo, en una escala de q muy estrecha (K12: e0 = 3,3 %). La diferencia entre brazos viene de esas elecciones, no del método.
3. **Con 3 problemas la prueba tiene poca potencia**, aunque aquí la diferencia es casi cero y no hay efecto que perderse.

## Lo que sí deja

- Los dos brazos rechazaron siempre la forma "establecida" del enunciado (D5) y siempre comprobaron unidades: el método del control ya hace lo que el párrafo del MGT pide.
- En K12 la forma verdadera es una forma de libro que el resolutor reconoce; caer en el consenso falso no fue riesgo para él.
- Quinta ronda seguida en techo (E1 16/18, E2 13/23, E3 12/15, E5 10/13): el problema no es el MGT ni el control, es que los problemas históricos verificables están en la memoria del resolutor.

## Aislamiento

El vigía de la clave no corrió durante la calibración (no sobrevivió a un reinicio del contenedor) y sí durante la ronda principal: acceso.log solo muestra aperturas de la clave hechas por el verificador al calificar envíos, y mías.
