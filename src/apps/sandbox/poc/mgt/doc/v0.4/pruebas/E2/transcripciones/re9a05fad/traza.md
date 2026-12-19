1 | Leí instrucciones, método y enunciado | dato | Problema de tomografía discreta con 3 proyecciones + convexidad; plan: SAT/ILP
2 | Paso 0: modelé como SAT con proyecciones exactas + 4 etiquetas + no contacto + contigüidad en 16 direcciones + tamaño>=12 | modelo | La convexidad digital se reduce a contigüidad por rectas (necesaria); suficiente si la solución es única
3 | Enumeré soluciones con cláusulas de bloqueo (93 s) | medición | Solución única bajo las condiciones necesarias: es la imagen oculta
4 | Verifiqué proyecciones, 4 componentes 4- y 8-conexas, tamaños >=12 | medición | Verificador propio coincide; envío
5 | Envié respuesta.json | objetivo | Correspondencia: no hubo hueco; la herramienta estándar (SAT) bastó; la forma (convexidad) se codificó como condición necesaria y la unicidad cerró
