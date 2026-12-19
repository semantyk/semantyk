1 | leí enunciado e instrucciones | objetivo | entiendo: reconstruir reducción transitiva desde bitácoras + manifiesto
2 | calculé relación de ancestros (0 violaciones, tol 0.1) y reducción transitiva | modelo | 608 pares ancestro, reducción 83 aristas; 33/47 del manifiesto coinciden
3 | histograma de holguras inicio(Y)-fin(X) | medición | pico en 0-0.15 (retardo de lanzamiento), fondo ~45/bin; holgura apretada = padre activo
4 | conteo de holguras apretadas por par vs reducción | medición | muchas aristas de la reducción tienen 0 hits apretados: probables falsos ancestros; ~45 aristas con >=15 hits son padres activos claros
5 | revisé aristas del manifiesto con 1 violación (-0.10,-0.11) y muchos hits apretados | supuesto de tolerancia | tol debe ser ~0.15 por ruido de reloj; T10->T04 y T11->T19 son reales
6 | núcleo = pares ancestro (tol 0.15) con >=3 hits apretados | modelo | 54 aristas, ninguna redundante; 33 coinciden con manifiesto; 26 aristas extra de la reducción de A, mayoría con 0 hits y holgura mínima grande
7 | añadí 6 aristas de holgura ~0 y T35->T40 del manifiesto (consistente, no implicada) | supuesto | respuesta de 61 aristas; descarto 6 del manifiesto que violan orden y 5 implicadas
8 | envío 1 válido con 61 aristas | objetivo | me quedo con esta respuesta
