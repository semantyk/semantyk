# Traza
1 | leí instrucciones, método y enunciado | objetivo | problema: predecir y(t) activos días 73-219 en SIR-like cerrado con datos tempranos + tamaño final
2 | calculé R0 por tamaño final z=0.6956 -> R0=1.71 | dato | fuente B: R0 alto
3 | estimé r~0.049/d y y/nuevos~5.3 -> SIR exponencial da R0~1.35 | modelo | hueco: SIR simple no reconcilia ambos extremos; candidatos: SEIR (latencia), periodo infeccioso Erlang-k
4 | ajusté SIR, SEIR, SIR-Erlang3 con NB-ish + restricción tamaño final | modelo/medición | SIR (phi 6.5) y SIR-Erlang3 (phi 16) fallan; SEIR phi 1.32 (consistente con ruido ~Poisson+): latencia no observada reconcilia r temprano con R0=1.71
5 | ajusté SEIR con E Erlang2/I Erlang2 y E1/I Erlang3 | modelo | sse indistinguible (~190) pero pico 8500-9400: incertidumbre estructural ~10%, los datos tempranos no distinguen forma de distribuciones (IS-07: no hay medición disponible)
6 | combiné SEIR(0.5), E2I2(0.3), E1I3(0.2); sd = dispersión estructural + relativa 4-18% | objetivo | envío 1 como cobertura frente a la forma no identificable
7 | ajusté E2I1, E1I2, E3I3: mismo sse, pico 8.5k-9.7k | modelo | la forma de las distribuciones no es identificable; el blend previo estaba cerca del centro
8 | envío 2: promedio de 6 variantes SEIR (leve peso extra a SEIR exponencial) | objetivo | respuesta final
9 | cierre MGT: barrera = SIR con un solo periodo no puede tener a la vez r temprano y R0 del tamaño final; componente = forma inicial (meta-modelo sin latencia); operación = TR-01 agregar compartimento E; encierro = forma de distribución no medible con datos disponibles
