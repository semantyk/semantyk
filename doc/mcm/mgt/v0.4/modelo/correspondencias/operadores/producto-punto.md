# MGT: producto punto (a · b)

2026-12-16 · Dan · MGT v0.10

El producto punto lleva dos vectores a un número. En su definición de origen es el producto de sus magnitudes por el coseno del ángulo que forman; en la vigente, cualquier forma bilineal simétrica y definida positiva.

## 1. Definición original

| Quién | Cuándo | Obra | Qué declaró |
| --- | --- | --- | --- |
| Grassmann | 1844 y 1862 | *Die Ausdehnungslehre* | El producto escalar aparece en 1844 (MacTutor); en 1862 el producto interior [A \| B], definido con el complemento |
| Hamilton | 1843 (carta a Graves, los cuaterniones); 1844 (leído el 11 de noviembre, impreso en 1847) | "On Quaternions", *Proc. Royal Irish Academy* | La parte escalar del producto de dos vectores es la longitud de uno por la proyección del otro, con signo menos si apuntan igual |
| Gibbs | 1881–1884 | *Elements of Vector Analysis*, núm. 13 | El *direct product*, escrito α.β |
| Gibbs y Wilson | 1901 | *Vector Analysis* | El nombre *dot product* |

> The direct product of α and β (written α.β) is the scalar quantity obtained by multiplying the product of their magnitudes, by the cosine of the angle made by their directions. (Gibbs, 1881)
>
> El producto directo de α y β (escrito α.β) es la cantidad escalar que se obtiene al multiplicar el producto de sus magnitudes por el coseno del ángulo que forman sus direcciones.

- **Definición vigente:** un producto interior sobre un espacio vectorial real es una forma bilineal simétrica y definida positiva, (x, x) > 0 si x ≠ 0; en el caso complejo, sesquilineal y hermítica (EoM). En una base ortonormal vale a₁b₁ + … + aₙbₙ. Peano (1888) dio el primer espacio vectorial axiomático, sin producto; el espacio de Hilbert abstracto, con producto interior, es de von Neumann (1927, según arXiv 1911.06630). Gibbs parte de magnitudes y ángulos; la definición vigente parte del producto. Quién invirtió el orden y definió el ángulo desde el producto: no verificado.
- **Signo:** α.β en Gibbs (1881); el punto de Wilson (1901) dio el nombre; (f, g) en von Neumann (1929). Heaviside escribía el producto escalar por yuxtaposición, ab.

## 2. Qué dice la definición y qué no

- **Dice:** un número a partir de dos vectores. Conmuta (núm. 15); se distribuye como en el álgebra (núm. 20); los vectores unitarios normales dan i.j = 0 (núm. 17).
- **No dice:** que sea la parte escalar de un cuaternión. Gibbs dice que sus principios son familiares, "bajo una forma algo distinta", a quien estudia cuaterniones, y que no los necesita. El signo se invirtió: con la regla de Hamilton, su parte escalar es menos el producto de Gibbs (cuenta nuestra).

## 3. En el MGT

Lo que dice la definición va en la columna "Definición"; lo que corresponde al MGT es lectura nuestra.

| Componente | Definición (fuente) | Lectura nuestra |
| --- | --- | --- |
| Foco | Dos vectores con magnitud y dirección (Gibbs) | El espacio donde se miden |
| Fin (¿qué pregunta responde?) | No lo declara | ¿Cuánto de b va en la dirección de a? |
| Formas iniciales | α y β | Dos formas con su carta |
| Isologías iniciales | Magnitud y dirección de cada uno | Qué es cada vector en el foco |
| Transformador | Multiplicar magnitudes por el coseno; los axiomas | El operador · |
| Transformación | Llevar dos vectores a un escalar | Proyectar y multiplicar |
| Isología final | α.β = s | El igual |
| Forma final | Una cantidad escalar | Una forma que no cambia al girar la base ortonormal |
| Isología de fin | i.j = 0: perpendiculares | El fin se cumple o no |

**Encaje:** encaja, y con un segundo papel: el producto da la medida de longitudes y ángulos, y en base ortonormal cada coordenada es el producto con un vector de la base. Leer eso como conformar, darle forma al vector en una carta, es nuestro (H10).

## 4. Qué pierde y cómo se recupera

| ¿Conserva o pierde? | Qué pierde | Cómo se recupera | Camino | Patrón |
| --- | --- | --- | --- | --- |
| Pierde | La parte de b perpendicular a a: (1, 0) · (0, 1) = (1, 0) · (0, 5) = 0 | La otra parte del producto de Hamilton, la vectorial (el *skew product* de Gibbs) | Guardar antes | PR-5 |
| Pierde | Cuáles vectores eran: muchos b dan el mismo número | Guardar los vectores, o productos con otros vectores | Elegir con información de fuera | PR-10 |
| Conserva, con a ≠ 0 (lectura nuestra) | El producto completo de Hamilton, escalar más vector, se deshace dividiendo entre a | Gibbs lo partió en dos productos, y cada uno por separado pierde | Invertir | Nuevo: partir una transformación que conserva en dos que pierden |

## 5. Dualidades

- **Las que declara la definición o sus axiomas:** el signo de Hamilton, menos o más según los vectores apunten igual u opuesto; directo y *skew* en Gibbs, uno conmuta y el otro cambia de signo (núm. 15); escalar y vector, las dos partes del cuaternión.
- **Las que leemos nosotros:** paralelo y perpendicular como los dos extremos del coseno; lo simétrico y lo alternado como dos mitades de una forma (determinante.md).

## 6. Huecos

- **Del operador:** sin producto interior, un espacio vectorial no tiene longitudes ni ángulos: las condiciones de Peano (1888) no los incluyen. El producto interior de Grassmann vale en n dimensiones (arXiv 2003.10728).
- **Del MGT que muestra:** la forma y su carta (H10, Q7); cuánto se pierde, aquí una dirección entera (H9, Q15); con qué se mide una isología inicial, que el MGT nombra sin decir de dónde sale la medida (por nombrar).

## 7. Para conversar con Dan

1. ¿La medida de una isología inicial es una forma más del MGT, o es parte del foco?
2. Gibbs partió el producto de Hamilton en dos que pierden. ¿El MGT prefiere la forma que conserva o las dos que se usan por separado?
3. ¿El signo de Hamilton (menos cuando apuntan igual) te dice algo sobre la dualidad de i?

## Fuentes

- Hamilton, "On Quaternions", *Proc. Royal Irish Academy* 3 (1847), leído el 11 de noviembre de 1844: https://www.maths.tcd.ie/pub/HistMath/People/Hamilton/Quatern2/Quatern2.html ; carta a Graves, 17 de octubre de 1843: https://www.maths.tcd.ie/pub/HistMath/People/Hamilton/QLetter/QLetter.html
- Gibbs, *Elements of Vector Analysis* (1881–1884), núm. 13–20: https://archive.org/download/elementsvectora00gibb/elementsvectora00gibb.pdf
- Grassmann (1862), art. 138 y 141, según "From Grassmann complements to Hodge-duality": https://arxiv.org/pdf/2003.10728
- MacTutor, "Abstract linear spaces" (Grassmann 1844, Peano 1888): https://mathshistory.st-andrews.ac.uk/HistTopics/Abstract_linear_spaces/
- Jeff Miller, "Earliest Uses of Symbols for Matrices and Vectors" y "Earliest Known Uses of Some of the Words of Mathematics (D)": https://mathshistory.st-andrews.ac.uk/Miller/mathsym/matrices/ y https://mathshistory.st-andrews.ac.uk/Miller/mathword/d
- Encyclopedia of Mathematics, "Inner product": https://encyclopediaofmath.org/wiki/Inner_product
- "Heaviside versus Gibbs" (Heaviside, ab): https://arxiv.org/pdf/2010.09679
- "Quantum theory and functional analysis" (von Neumann, 1927): https://arxiv.org/pdf/1911.06630
