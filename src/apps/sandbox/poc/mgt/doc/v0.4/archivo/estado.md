# MGT v0.5: estado del laboratorio (rescatado 2026-12-15)

Fuente: chat claude.ai "⚙️ MGT (v0.5) • MCM" (proyecto 💡Semantyk). Mensajes 235–265.

## Resultados
| Ronda | Versión | Con MGT | Sin MGT |
|---|---|---|---|
| R1 | v7 | 18.5 intentos prom. | 41.5 |
| R2 | v7 | 31/32 resueltos, 42 intentos prom. | 32/32, 32 intentos |
| R3 | v8 | 22/32 (equipos 5,6,5,6) | 24/32 (7,6,5,6) |

## R3 por problema (4 equipos por lado)
| Problema | MGT v8 | Sin MGT |
|---|---|---|
| P1 Schur | 3 | 2 |
| P2, P3, P4, P6, P8 | igual | igual |
| P5 45 puntos en cubo | 0 | 2 |
| P7 cintura 5, n=60 | 0 | 1 |

- MGT más rápido en lo que resolvió (P3: 4 intentos vs 7–11).
- MGT impuso simetrías/redes que lo atraparon en P5/P7; se rindió antes (~75 intentos vs ~96).
- Sin MGT ganó con muchos arranques sin estructura y búsqueda entre soluciones inválidas penalizadas (P7), y GA que combina soluciones (P4).
- Pendiente: P6, valores MGT 0.907/0.912; verificar contra récord (~0.9414, arXiv 2508.02803).

## v8 (reglas)
1. Probar el programa primero en un caso mínimo.
2. Si mejora, persistir sin cambiar nada.
3. Si se estanca 2 intentos, ubicar el bloqueo en su componente (Transformador = potencia; Forma inicial = arranque; Transformación = método; Medición).
4. No cambiar de operación sin diagnóstico.

## v9 (reglas, según el chat; texto completo no recuperable)
1. Antes de imponer una estructura, comprobar que el objetivo cabe en ella.
2. Si varias versiones de la misma estructura dan el mismo valor, la estructura es la barrera: quitarla.
3. Permitir buscar entre soluciones inválidas cuando el espacio válido es estrecho.
4. No rendirse mientras queden intentos.

## Siguiente
Ronda 4: v9 vs sin MGT, 8 problemas nuevos. Esperaba el sí de Dan en el chat original.

## No recuperable
Vivían en /home/claude/ del sandbox del chat, no como archivos guardados: textos de prompts v7/v8/v9, verificadores verify_Pk.py, run.py, testigos, scripts de calibración, logs de los 8 equipos.
