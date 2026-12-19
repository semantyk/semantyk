1 | Leí instrucciones, enunciado, datos | dato | Dos series L=1 (t corto) y L=3 (t largo); consulta L=8 con t hasta 2735
2 | Hipótesis de escalamiento y(t,L)=L^a g(t/L^b) (mismo mecanismo, autosemejanza) | modelo | Pico L=1 ~t=1.8, L=3 ~t=24, altura 1.04 vs 1.45 -> b~2.3?, a~0.3
3 | Ajuste colapso con spline B en log-log, perfil en b | modelo/medición | Sin restricción b es degenerado (series se separan); con b en [1.5,2.8] mínimo claro b≈2.15, a≈0.30, SSE 0.0173 (σlog≈0.0157 ~ ruido 1.5%), robusto a nº de nudos
4 | Ajuste paramétrico y=A L^a s^m/(1+s^n)^k, s=t/(τL^b) | modelo | Confirma a=0.295±0.007, b=2.147±0.018; residuos ~ruido sin patrón; predicción L=8 pico ~1.9 cerca t~185
5 | Bootstrap paramétrico (150) de ambos métodos | medición | Spline y paramétrico coinciden <1%; sd estadística rel 0.8-3.3% (mayor en tiempos cortos, donde el colapso depende más de b)
6 | Sensibilidad a b fijo (2.0, 2.1, 2.2) | supuesto | b=2 (difusión pura) rechazado (SSE 0.032 vs 0.0174); ±0.05 en b mueve predicciones ~±10% en tiempos cortos y ~±4% en tardíos; mantengo b ajustado
7 | Escribí revision/01.md y envié resp01.json | objetivo | Formato válido (1/8); me quedo con esta respuesta
