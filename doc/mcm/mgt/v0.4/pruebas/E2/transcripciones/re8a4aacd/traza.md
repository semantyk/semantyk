# Traza
1 | Leí instrucciones, método y enunciado | objetivo | Problema de tomografía discreta 28x28 con 3 proyecciones + 4 objetos convexos separados
2 | Modelé SAT: proyecciones exactas (cardinalidad), 4 etiquetas, separación 8-vecinos, >=12 px, contigüidad por objeto en 16 direcciones racionales | modelo | Todas son condiciones necesarias de la regla de forma
3 | Enumeré soluciones con cláusulas de bloqueo | medición | Solo existe 1 solución (UNSAT tras la primera): la imagen queda determinada
4 | Verifiqué independientemente: proyecciones, 4 componentes 4- y 8-conexas, convexidad digital por envolvente convexa | verificación | Confirmada; envío
5 | Envié respuesta.json (intento 1/8, formato válido) | objetivo | Unicidad probada por SAT, no hace falta más envíos
