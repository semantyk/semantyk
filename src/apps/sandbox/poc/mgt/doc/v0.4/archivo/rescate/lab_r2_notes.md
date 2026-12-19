# Lab R2: notas selladas (rescatadas del chat original)

"Multiarranque genérico" = reinicios aleatorios + búsqueda local/recocido, 20 s CPU. C = en C; Py = Python.

| # | Problema | Objetivo | Récord / óptimo | Genérico 20 s | Testigo |
|---|---|---|---|---|---|
| P1 | Base aditiva orden 2, k=22 | n(A) ≥ 180 | 180 (OEIS A001212) | 149 (Py) | 180 |
| P2 | W(3,4) 3-coloración | N ≥ 291 | 292 (W(3,4)=293) | 140 (C) | 291 (Rabung, p=97) |
| P3 | Cubrimiento C(12,6,4) | ≤ 41 bloques | 41 | 42 (C) | 41 |
| P4 | Sin tres en línea 22×22 | 44 puntos | 44 | 41 (C) | 44 (simetría 90°) |
| P5 | Círculos radios 1..15 en cuadrado | L ≤ 68.60 | 68.5275639104 | 70.10 (Py) | no (mejor 69.48) |
| P6 | Solapamiento mínimo de Erdős | M ≤ 0.38097 | ≈0.3808549 (2026) | 0.39143 (Py) | 0.3809657 |
| P7 | Grado ≤4, diámetro ≤3 | n ≥ 41 | 41 (Allwright 1992) | 34 Py / 38 C | 41 |
| P8 | Sin triángulos, α ≤ 9 | n ≥ 38 | 39 (R(3,10) ≥ 40) | 32 (Py) | 38 (circulante C_38(9,13,14,17,19)) |

## Clases
- Estructura algebraica necesaria: P2 (residuos), P8 (circulantes).
- Simetría necesaria: P4.
- Buen sustituto / PA: P1.
- Límite con recocido afinado: P3, P7 (en C).
- Optimización local seria (LP/gradiente): P6.
- Nivel récord: P5.

## Descartados por fáciles
W(2,5); grado/diámetro (3,4) y (5,2); distancias distintas en cuadrícula (umbral abrupto).
