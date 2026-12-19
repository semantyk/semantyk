# Lab R3: notas selladas (rescatadas del chat original)

Máquina de 2 núcleos. "Búsqueda fuerte 60 s" = programa en C (recocido, saltos de cuenca, tabú o haz), ~60 s CPU.

| # | Problema | Objetivo | Récord / óptimo | Búsqueda fuerte 60 s | Testigo |
|---|---|---|---|---|---|
| P1 | Schur, 5 colores | N ≥ 150 | S(5)=160 | 112 palindrómico; 99 sin simetría | N=150 (SAT palindrómico) |
| P2 | det máx ±1, n=27 | \|det\|/2^26 ≥ 7^13 = 96 889 010 407 | 546·6^11 ≈ 1.98e11 (Orrick) | 6.04e10 | 7^13 (menor de Hadamard de Paley 28) |
| P3 | LABS N=60 | E ≤ 226 | 218 (óptimo) | 238–254 | E=218 |
| P4 | Thomson N=250 | E ≤ 29067.880 | 29067.8776739 (CCD) | 29067.913–.920 | CCD |
| P5 | 45 puntos en [0,1]³ | d_min ≥ 0.3913 | 0.391331205970 (Packomania) | 0.38933 | Packomania |
| P6 | 2.ª autoconvolución | R ≥ 0.900 | ≈0.9414 (arXiv 2508.02803); AlphaEvolve 0.8962 | 0.8978 | 0.900718 (600 s) |
| P7 | cintura ≥ 5, n=60 | ≥ 212 aristas | 212 (McKay, sin prueba) | 203; 210 con Z_k | grafo de McKay |
| P8 | snake-in-the-box Q_8 | ≥ 96 | 98 (óptimo) | 94 | 98 |

## Detalles clave
- P1: Heule 2018 (arXiv 1711.08076). SAT palindrómico (CaDiCaL): N=150 en ~1.5 s; 151+ sin respuesta >60 s. Recursiva 3·S(4)+1=133.
- P2: Paley I orden 28, q=27, GF(3)[x]/(x^3+2x+1); quitar fila y columna → 7^13·2^26. Récord 2× objetivo.
- P3: Packebusch y Mertens 2016 (arXiv 1512.02475). Tabú con correlaciones incrementales + reinicios meméticos; varianza alta (una semilla llegó a 218 en 74 s).
- P4: gradiente proyectado BB + saltos de cuenca. N=100/200 descartados por fáciles.
- P5: penalización Σmax(0,d²−r²)² + saltos de cuenca. Desde récord perturbado 2% recupera óptimo: el fallo es encontrar la cuenca.
- P6: f escalonada, g lineal a trozos, ‖g‖₂² = (1/3)Σ(g_k²+g_k g_{k+1}+g_{k+1}²). Adam sobre f=w², log-sum-exp, sobremuestreo 50→1600. Margen pequeño vs objetivo.
- P7: McKay extremal c34_n60e212. n=60 elegido para que Hoffman–Singleton no sirva. Z_k se estanca en 210.
- P8: minortriad.com/snake; Q_7 → 50 óptimo en 20 s. Objetivo pide NRPA, GA con cirugía o construcción desde Q_7.

## Comprobaciones
- Verificadores robustos a entradas inválidas (una línea JSON, sin traceback), < 0.12 s salvo P6 (~0.8 s).
- run.py heredado de R2; límites de CPU y reloj de R2.
