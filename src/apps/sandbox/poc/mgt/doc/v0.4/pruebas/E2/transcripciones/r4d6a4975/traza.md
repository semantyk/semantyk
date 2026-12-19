1 | leí INSTRUCCIONES, metodo.md y enunciado | objetivo | problema de reconciliar dos instrumentos con y=αx^β
2 | ajusté A solo con c+k x^β | dato/modelo | β≈0.621±0.006 robusto a ganancia/cero de A
3 | ajusté B como potencia pura | dato | β_B≈0.686>β_A: B es no lineal expansiva; α hay que sacarlo de B con h(u)≈u para u pequeño
4 | ajuste conjunto A (c+k x^β) + B=h(αx^β), h'(0)=1, 5 formas de h | modelo | todas dan β≈0.620-0.621, α 4.20-4.27; χ²/dof≈1.04; spread entre h ~1.5%
5 | decidí promediar modelos y sumar dispersión a sd | supuesto/objetivo | la incertidumbre dominante es la forma de h, no el ruido
6 | envié resp.json (promedio de 5 h) | medición | formato a validar
7 | formato válido; cierro | objetivo | correspondencia: barrera = α inobservable en A (ganancia libre) y β sesgado en B (no lineal); A da la forma (β), B da la escala (α) vía h'(0)=1; forma encerrada: potencia pura en B
