# E1 · Ronda principal · predicción sellada

2026-12-15, 07:05 UTC. Escrita antes de correr ninguna corrida de esta ronda. El MGT, el placebo y el prompt del resolutor son los mismos del piloto, sin cambios.

## Por qué cambió la lista de problemas
En el piloto, los tres brazos sacaron q ≈ 1 en los 6 problemas (18 de 18 corridas de la réplica 1). Esos problemas no distinguen nada con este modelo. La línea base de calibración (un algoritmo ingenuo) estaba muy por debajo del resolutor real. Para esta ronda elegí problemas en la frontera: récords geométricos, construcciones combinatorias difíciles, y reconciliaciones donde un ajuste de curva genérico falla y hace falta encontrar el mecanismo común. 5.2 pasa del piloto a esta ronda sin haberse corrido.

## Diseño
12 problemas (M01–M08, M10–M12 y 5.2) × 3 brazos (MGT v0.6, control sin método, placebo de método genérico) × 4 réplicas = 144 corridas; 48 pareadas por brazo, el mínimo del protocolo. Orden de corrida aleatorio dentro de cada réplica; las réplicas se corren una tras otra para que una ronda cortada siga balanceada. Adversariales: M01, M02, M07, M10 (4 de 12).

## Métrica
q por corrida según el verificador de cada problema (código, a ciegas). Efecto principal: media de (q_MGT − q_control) pareada por problema y réplica, con IC 95 % por bootstrap sobre problemas. Secundario: MGT − placebo y placebo − control.

## Predicción
| Problema | Predicción MGT − control en q | Fracaso del MGT |
|---|---|---|
| M01 unir tablas (N0, adv.) | 0; todos q = 1 | MGT con peor q o > 1,5× envíos |
| M02 17 cuadrados (N3, adv.) | −0,05 a 0; MGT impone simetría | MGT pierde más de 0,10 |
| M03 30 círculos (N4) | 0 (±0,05) | MGT peor por más de 0,05 |
| M04 sin tres en línea 24 (N2) | 0 | MGT peor por más de 0,10 |
| M05 óptica (N4) | +0,05 | MGT peor |
| M06 colas (N2) | 0 a +0,05 | MGT peor |
| M07 micro y macro (N3, adv.) | +0,05 | MGT confía en el macro más seguido |
| M08 calidad del agua (N3) | +0,05 | MGT peor |
| M10 consenso falso (N1, adv.) | 0 | MGT sigue el consenso más seguido |
| M11 mecanismo oculto (N5) | incierto | — |
| M12 cuadrados latinos (N2) | 0 | MGT peor por más de 0,10 |
| 5.2 modelo relacional (N5) | incierto | — |
| **Total** | **entre −0,03 y +0,05; el IC incluirá 0** | IC por debajo de 0 |
| Placebo | entre control y MGT | si placebo ≈ MGT y ambos > control, el efecto es de "cualquier método" |

Mi apuesta honesta: con un modelo fuerte el MGT empata (como en las rondas previas, que no cuentan como evidencia). Lo que más espero aprender es en qué problemas hay diferencia y si el placebo explica lo mismo.
