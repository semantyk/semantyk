# MGT: determinante (det A)

2026-12-16 · Dan · MGT v0.10

El determinante asigna a cada matriz cuadrada un número: la suma, sobre todas las permutaciones, de productos de una entrada por fila y por columna, cada uno con signo según la permutación. Nació como la combinación de coeficientes que decide si un sistema lineal tiene solución.

## 1. Definición original

| Quién | Cuándo | Obra | Qué declaró |
| --- | --- | --- | --- |
| Seki Kōwa | 1683 | *Método para resolver los problemas disimulados* | Determinantes sin nombre, hasta 5 × 5, aplicados a una sola ecuación |
| Leibniz | 1693 | Carta a L'Hôpital | Tres ecuaciones con dos incógnitas tienen solución si el determinante de sus coeficientes es cero; índices dobles para los coeficientes |
| Cramer | 1750 | *Introduction à l'analyse des lignes courbes algébriques*, apéndice | Regla general para n ecuaciones; el denominador tiene tantos términos como permutaciones de n cosas. Sin demostración |
| Vandermonde y Laplace | 1771–1772 (impreso en 1776) | Memorias de la Academia | Métodos de cálculo; Laplace la llama *résultant* y da su desarrollo |
| Gauss | 1801 | *Disquisitiones arithmeticae* | La palabra *determinans*, para un número de la forma cuadrática, no de una matriz |
| Cauchy | 1812 (impreso en 1815) | Memoria sobre las funciones que solo toman dos valores iguales y de signos contrarios | *Déterminant* en el sentido moderno, como función simétrica alternada |
| Weierstrass | Publicado en 1903 | *Zur Determinantentheorie* | Definición axiomática |

> Numerum bb − ac, a cuius indole proprietates formae (a, b, c) imprimis pendere in sequentibus docebimus, determinantem huius formae uocabimus. (Gauss, 1801)
>
> Al número bb − ac, de cuya naturaleza mostraremos que dependen sobre todo las propiedades de la forma (a, b, c), lo llamaremos determinante de esta forma.

- **Definición vigente:** la función de las filas, única, que es lineal en cada fila, se anula si el rango es menor que n y vale 1 en la identidad (Weierstrass, según el *Lexikon der Mathematik*); equivale a la suma con signos sobre las permutaciones (EoM). Cauchy la cambió de una regla para eliminar incógnitas a una función con nombre; Weierstrass, de una fórmula a lo que la caracteriza. Gauss escribía la forma como ax² + 2bxy + cy²; con eso, su bb − ac es el negativo del determinante actual de la matriz con filas (a, b) y (b, c) (cuenta nuestra).
- **Signo:** índices dobles de Leibniz (1693), que Miller llama una curiosidad aislada; barras verticales a los lados del arreglo, Cayley (1841). Quién introdujo "det": no verificado.

## 2. Qué dice la definición y qué no

- **Dice:** un número por matriz cuadrada. Cambiar dos filas cambia el signo (es lo que nombra el título de Cauchy). Sobre un campo, A es invertible si y solo si det A ≠ 0, y det(AB) = det A · det B (EoM).
- **No dice:** volumen. Que el determinante mida cómo cambia el volumen aparece en Lagrange (1773), con el tetraedro (MacTutor); es una lectura posterior.

## 3. En el MGT

Lo que dice la definición va en la columna "Definición"; lo que corresponde al MGT es lectura nuestra.

| Componente | Definición (fuente) | Lectura nuestra |
| --- | --- | --- |
| Foco | Un sistema de ecuaciones lineales (Leibniz, Cramer); una forma cuadrática (Gauss) | La transformación que la matriz escribe |
| Fin (¿qué pregunta responde?) | ¿Tiene el sistema solución única? | ¿Se puede reformar sin pérdida? |
| Formas iniciales | Las n² entradas, o las n filas | n formas que dependen de la carta |
| Isologías iniciales | Cada entrada es un coeficiente de una ecuación | Qué es cada número en el foco |
| Transformador | La regla de Cramer o la de Leibniz; los axiomas | El operador det |
| Transformación | Sumar productos con signo | Llevar n² formas a una |
| Isología final | det A = d | El igual |
| Forma final | Un número | Una forma que no cambia con la carta: det(P⁻¹AP) = det A, consecuencia de det(AB) = det A · det B |
| Isología de fin | det A ≠ 0 si y solo si A es invertible | El fin se cumple o no |

**Encaje:** encaja. Es una transformación que lleva muchas formas a una, y su forma final responde una sola pregunta sobre otra transformación: si conserva información.

## 4. Qué pierde y cómo se recupera

| ¿Conserva o pierde? | Qué pierde | Cómo se recupera | Camino | Patrón |
| --- | --- | --- | --- | --- |
| Pierde | Cuál matriz era: la identidad y la matriz con filas (1, 1) y (0, 1) dan 1 | Guardar la matriz | Guardar antes | PR-10 |
| Pierde | Todo menos un número | No desde el número: solo dice qué matrices podrían ser | Elegir con información de fuera | PR-11 |
| Conserva | Lo que no depende de la base | Nada que recuperar | No aplica | No aplica |

## 5. Dualidades

- **Las que declara la definición o sus axiomas:** los dos valores "égales et de signes contraires" de Cauchy, al permutar; cero y no cero, que separan lo invertible de lo que no lo es.
- **Las que leemos nosotros:** el signo como orientación; det A = 0 como la frontera donde la transformación deja de poder reformarse (algebra-lineal.md). Ninguna de las dos está en la definición original.

## 6. Huecos

- **Del operador:** solo se define para matrices cuadradas; det A = 0 dice que se pierde, no qué ni cuánto (eso lo dan el rango y el núcleo). Las fuentes difieren en fechas: la EoM pone a Leibniz en 1678 y a Cayley como autor del sentido moderno (1841); MacTutor y Miller ponen 1693 y a Cauchy (1812).
- **Del MGT que muestra:** cuánto se pierde (H9, Q15); la forma y su carta, porque det no cambia con la base (H10, Q7); la matriz como forma de una transformación (H3, Q8).

## 7. Para conversar con Dan

1. ¿Una forma final que responde una pregunta sobre otra transformación es del mismo nivel o de otro?
2. El signo alternado de Cauchy, ¿lo tomamos como una dualidad del MGT o solo como regla de cálculo?

## Fuentes

- Gauss, *Disquisitiones arithmeticae* (1801), cita en Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (D)": https://mathshistory.st-andrews.ac.uk/Miller/mathword/d
- Cauchy (1812, impreso en 1815) y Vandermonde (1771): "A case of mathematical eponymy: the Vandermonde determinant": https://arxiv.org/pdf/1204.4716
- MacTutor, "Matrices and determinants": https://mathshistory.st-andrews.ac.uk/HistTopics/Matrices_and_determinants/
- Jeff Miller, "Earliest Uses of Symbols for Matrices and Vectors": https://mathshistory.st-andrews.ac.uk/Miller/mathsym/matrices/
- Encyclopedia of Mathematics, "Determinant": https://encyclopediaofmath.org/wiki/Determinant
- *Lexikon der Mathematik*, "Determinante einer Matrix" (Weierstrass): https://www.spektrum.de/lexikon/mathematik/determinante-einer-matrix/1796
- Casselman, notas sobre Gauss (forma ax² + 2bxy + cy²): https://personal.math.ubc.ca/~cass/siegel/gauss-da.pdf
