# Problema: dos clasificaciones de cobertura del suelo

Dos sistemas clasificaron los mismos 3 000 píxeles con esquemas distintos: el esquema A tiene 8 clases (A1 a A8) y el esquema B tiene 7 (B1 a B7). `pixeles.csv` da, para cada píxel, su clase en A y su clase en B. Los dos esquemas se construyeron agrupando de forma distinta unas mismas categorías de cobertura que no se publican. Cada sistema se equivoca en una pequeña fracción de los píxeles.

**Tarea:** para cada par (Ai, Bj), di qué relación tienen como conjuntos de categorías:

- `equivalente`: cubren las mismas categorías.
- `mas_amplia`: Ai incluye todas las categorías de Bj y más.
- `mas_estrecha`: Ai está contenida en Bj, que tiene más.
- `solapada`: comparten algunas categorías y cada una tiene categorías que la otra no.
- `disjunta`: no comparten ninguna.

**Respuesta:** un archivo JSON con las 56 claves `"Ai|Bj"` (por ejemplo `"A3|B5"`) y como valor una de las cinco relaciones.

Se califica al final contra las relaciones verdaderas (F1 sobre los pares no disjuntos); la respuesta de cada envío solo dice si el formato es válido. Cuenta el último envío válido.
