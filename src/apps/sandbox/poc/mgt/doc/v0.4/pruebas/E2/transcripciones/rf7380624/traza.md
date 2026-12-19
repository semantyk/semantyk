1 | Leí enunciado y datos | dato | Tomografía discreta 3 direcciones + 4 convexos; plan: SAT/ILP
2 | Modelo SAT: 4 etiquetas, proyecciones exactas, no-contacto 8-vecinos, contigüidad en filas/cols/diags/antidiags, >=12; verificación posterior convexidad digital y 4 componentes | modelo | enumerar soluciones para ver unicidad
3 | Primera solución SAT valida (4 comp, convexas); enviada | medición | hay candidato; falta ver unicidad
4 | Enumeración: 2a solución no hallada en 165s | medición | prueba de unicidad difícil; añado ruptura de simetría de etiquetas y contigüidad en direcciones (1,2),(2,1),(1,3).. | modelo
5 | Con restricciones extra (necesarias), tras la 1a solución el problema es UNSAT | medición | solución única bajo condiciones necesarias; el envío 1 es la imagen oculta | objetivo
