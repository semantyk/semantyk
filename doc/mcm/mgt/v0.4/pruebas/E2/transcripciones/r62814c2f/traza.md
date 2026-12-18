1 | Leí instrucciones, método y enunciado | objetivo | Tarea: clasificar 2885 candidatos; F1
2 | Conteos: E1=1330,E2=3180,ambas=1101; candidatos = todas las aristas de una sola vista + 577 en ninguna | dato | vista_1 solo pierde (p2≈0.83); 229 E1-only son verdaderas seguras; E2-only es mezcla
3 | Histogramas de vecinos comunes por grupo | medición | 'ninguna' tiene todos cnH>=2 (señuelos seleccionados por estructura); E2-only parece ~43% verdaderas por cola de cn1; falsas casi aleatorias en grafo confiable pero algo agrupadas en H
4 | Rasgos espectrales y Louvain | modelo | Fuerte estructura de comunidades (mod 0.68): verdaderas 83% misma comunidad, E2only 40%, aleatorio 13%; detecto fuga (arista presente al calcular embedding) -> usar validación cruzada por pliegues
5 | Logística CV verdaderas vs E2only (AUC 0.72) y anclaje | medición | pi(E2only verdaderas)≈0.39-0.46; p1≈0.56, M≈2380; esperado ~126 verdaderas en 'ninguna' (pi_n≈0.22)
6 | Anclaje para 'ninguna' | medición | pi_n por anclaje no se estabiliza (0.02-0.12): pocas verdaderas en 'ninguna' o mi supuesto falla; construyo muestra propia de señuelos (no-aristas con cnH>=2) para medir pi_n por mezcla
7 | Comparé 'ninguna' con mis señuelos (no-aristas cnH>=2) | medición | Casi idénticos en todos los rasgos: 'ninguna' ≈ solo señuelos, pi_n≈0 -> no declarar casi ninguno
8 | Envío 1: E1only (229) + E2only con posterior>=0.59 (829) = 1058; 'ninguna' excluida | objetivo | F1 esperado ~0.81 (según mi modelo)
9 | Plan: refinar grafo (pesar aristas E2only por posterior) y recalcular rasgos | transformación | hipótesis: H contaminado (~1200 falsas) diluye rasgos; grafo limpio mejora AUC
10 | Ronda 2: AUC 0.72->0.74 pero pi estimado cae a 0.31 y difiere por referencia | medición | sospecho fuga: q de ronda 1 usó rasgos de G1 donde las aristas E1 estaban presentes -> sesgo pro-E1; rehago q solo con rasgos de H (simétricos)
11 | Ronda 3 sin fuga: AUC 0.722 ≈ ronda 1 | medición | la ganancia de ronda 2 era fuga; el límite parece intrínseco (aristas verdaderas entre comunidades ≈ falsas aleatorias). Queda calibrar cuántas E2only incluir
12 | Ensamble rondas 1+3, calibración logística cuadrática, pi=0.41 estable (0.41-0.43); umbral F1 esperado q>=0.435 | decisión | Envío 2 (final): 229 E1only + 849 E2only = 1078; 'ninguna' fuera
13 | Cierre MGT: barrera = mezcla verdadera/falsa sin etiquetas en E2only; se rompió con PU (referencia limpia = aristas de vista_1) + anclaje para pi; la forma 'grafo refinado' encerró por fuga; la falla que más enseñó fue la fuga de ronda 2 | otro | listo
