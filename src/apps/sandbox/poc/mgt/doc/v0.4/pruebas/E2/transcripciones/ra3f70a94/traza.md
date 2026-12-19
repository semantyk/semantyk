1 | leí INSTRUCCIONES, metodo.md, enunciado y datos | dato | Problema: SIR-like cerrado, reconciliar crecimiento temprano con tamaño final
2 | calculé z=114175/164149=0.6956 → R0=-ln(1-z)/z≈1.71 (válido para cualquier distribución de etapas con mezcla homogénea) | modelo | R0 fijado por el extremo final
3 | regresión log-lineal temprana: r≈0.050/día, activos/nuevos≈5.2 | medición | SIR exponencial daría D≈7, R0=1+rD≈1.35 ≠ 1.71: choque entre extremos
4 | hipótesis C: fase latente no activa antes de ser caso activo (SEIR): R0=(1+rD)(1+rL) → L≈5 días; Erlang en I no cuadra (ratio 8.3) | modelo | candidato SEIR; ajustar con R0 fijado por tamaño final
5 | ajuste NB (R0 fijo=1.71) de familias SIR/SEIR con etapas Erlang | medición | SIR nll 664-810, SEIR(kE=1) nll≈569 para kI=1,2,3: latencia confirmada; forma de I poco identificada
6 | predicciones zona X por familia | modelo | pico ~día 139, altura 8400-9400 según forma de I (kE=1); kE≥2 peor ajuste; promedio ponderado por verosimilitud
7 | sensibilidad al tamaño final ±1% | medición | cambio ≤1-2%: el extremo final está bien anclado; incertidumbre dominante = forma de I y parámetros tempranos
8 | incertidumbre paramétrica por Hessiano + 40 muestras (SEIR 1,2) | medición | sd paramétrica ~4% en el pico; combino con dispersión entre formas de I
9 | respuesta = promedio ponderado por verosimilitud de SEIR kE=1 kI=1,2,3 (+kE=2,kI=1); sd = sqrt(var param + var entre modelos) | objetivo | listo para enviar
10 | envié respuesta.json (intento 1/8, formato válido) | objetivo | cierre: barrera en forma inicial (supuesto SIR sin latencia); FI-01/TR-01 agregar fase latente reconcilió crecimiento temprano y tamaño final; la forma de I quedó poco identificada → promedio de modelos
