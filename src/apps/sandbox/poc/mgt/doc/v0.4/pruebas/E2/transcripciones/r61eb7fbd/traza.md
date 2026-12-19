1 | Leí instrucciones, método y enunciado | objetivo | Tarea: estimar s en 40 días sin B; ambas estaciones posiblemente sesgadas
2 | Medí B-A vs día y refs | dato | B-A deriva linealmente -0.00336/día (resid 0.158 = ruido combinado); refs (días 5-23) dan A sesgo ~+0.12..0.27, B ~+0.72; hay que decidir cuál deriva
3 | Comparé año2-año1 y pendiente de error vs refs | supuesto (s periódica) | A sube +1.31 interanual (≈deriva 1.23), B ≈0; pendiente eA en refs 0.0088±0.004 → la deriva es de A; B estable con offset ~+0.7
4 | Ajusté s=A-(a0+a1*dia), a1=0.00336 de B-A, a0=0.144 combinando refs A (0.139) y B vía B-A (0.177), consistentes | modelo | C única explica A, B y refs con 3 parámetros; prediccion = A corregida, sd ~0.06
5 | Envié resp1.json (válido); verifiqué con ajuste armónico+tendencia: A 0.0036/día, B 0.0005/día | medición | Confirma que la deriva es de A y B es estable; no hace falta otro envío
6 | Cierre MGT | otro | Barrera: refs solo en días 5-23 no anclan la deriva; la rompió una forma C (s periódica + A con deriva lineal + B con offset fijo) de la que salen A, B y refs
