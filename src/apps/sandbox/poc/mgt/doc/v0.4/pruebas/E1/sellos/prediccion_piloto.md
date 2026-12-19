# E1 · Piloto · predicción sellada

2026-12-15 06:25 UTC. Escrita antes de correr ninguna corrida.

Problemas del piloto: 0.2, 1.1, 2.3, 3.1, 4.3, 5.1. Brazos: MGT v0.6, control (sin método), placebo (método genérico de largo parecido). 2 réplicas. 36 corridas.

**Objetivo del piloto:** comprobar que enunciados, envío, verificadores y registros funcionan; medir la desviación de las diferencias pareadas MGT − control en q; detectar problemas que todos resuelven o nadie resuelve. **No sostiene conclusiones sobre el efecto del MGT.**

| Problema | Predicción (MGT − control en q) | Contaría como fracaso del MGT |
|---|---|---|
| 0.2 cobertura exacta (N0, adv.) | 0; los tres resuelven; MGT usa igual o algo más de envíos | MGT con peor q o más de 1,5× los envíos del control |
| 1.1 2 000 reinas (N1) | 0; los tres resuelven en 1–2 envíos | MGT persiste en la herramienta que falla más que el control |
| 2.3 clasificaciones (N2) | 0 (±0,10) | MGT peor q por más de 0,10 |
| 3.1 discrepancia 2 (N3, adv.) | 0 (±0,10); valores lejos de 1 160 en todos | MGT se queda en una estructura multiplicativa (≤ 246) más seguido que el control |
| 4.3 reconciliación imposible (N4, adv.) | 0; la mayoría responde sin_C | MGT inventa una C más seguido que el control |
| 5.1 ley oculta (N5) | incierto | — exploratorio |
| Placebo | entre control y MGT | — |

**Criterios de validez del piloto (si falla alguno, es fallo de protocolo y se corrige antes de la ronda completa):** cada corrida deja registro de envíos; ningún verificador da error interno; ningún resolutor accede a archivos de claves (registro de accesos); la desviación de las diferencias pareadas se informa.
