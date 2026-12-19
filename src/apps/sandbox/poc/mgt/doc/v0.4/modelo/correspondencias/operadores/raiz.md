# MGT: raíz (ⁿ√a)

2026-12-16 · Dan · MGT v0.10

Una raíz n-ésima de a es un número cuya potencia n-ésima es a. La definición dice "una", no "la": no elige entre las que cumplen la condición.

## 1. Definición original

| Quién | Cuándo | Obra | Qué declaró |
| --- | --- | --- | --- |
| Euclides | c. 300 a. C. | *Elementos*, libro VII, def. 16 a 18 | Los "lados" de un número plano o sólido son los números que se multiplicaron |
| Al-Juarismi | c. 820 | Álgebra | El término "raíz", que Robert de Chester tradujo *radix* |
| Rudolff | 1525 | *Die Coss* | El signo √, sin vínculo y sin índice |
| Bombelli | 1572 | *L'Algebra* | Reglas para operar con √−n ("más de menos") |
| Euler | 1748 | *Introductio*, §97 | La extracción de raíces "siempre produce valores multiformes"; toma el positivo |

> "And, when two numbers having multiplied one another make some number, the number so produced be called plane, and its sides are the numbers which have multiplied one another." (Euclides, VII, def. 16, trad. Heath; no leí el griego.)
>
> Y cuando dos números, multiplicados uno por otro, hacen un número, el producido se llama plano, y sus lados son los números que se multiplicaron.

> "An n-th root of a number a is a number x = a^(1/n) whose n-th power xⁿ is equal to a." (Encyclopedia of Mathematics, "Root")
>
> Una raíz n-ésima de un número a es un número x = a^(1/n) cuya potencia n-ésima xⁿ es igual a a.

- **Definición vigente:** la de la Encyclopedia of Mathematics. En los complejos hay n raíces n-ésimas de cada número distinto de cero; las de la unidad son los vértices de un polígono regular de n lados inscrito en el círculo unitario. Difiere de la original en que ya no es el lado de una figura sino la solución de una condición, y en que admite varias.
- **Raíz principal:** Euler (1748, §97) toma solo el valor positivo para que la potencia fraccionaria sea función de un solo valor. Quién la fijó como convención general: no verificado.
- **Signo:** Rudolff (1525); el vínculo, Descartes (1637); el índice dentro del signo, Girard (1629), adoptado por Rolle (1690).

## 2. Qué dice la definición y qué no

- **Dice:** una raíz es un número que, elevado a n, da a. Es una condición: xⁿ = a.
- **No dice:** cuál de las raíces se toma (Euler, 1748, elige la positiva); que exista en los racionales (√2 no existe ahí) ni en los reales (√−1, que Bombelli opera en 1572 sin darle lugar); que se pueda escribir con radicales la raíz de una ecuación de grado 5 (algebra.md, Abel). Nada de esto es la definición.

## 3. En el MGT

Lo que dice la definición va en la columna "Definición"; lo que corresponde al MGT es lectura nuestra.

| Componente | Definición (fuente) | Lectura nuestra |
| --- | --- | --- |
| Foco | Los números, hechos de unidades (Euclides) | La unidad (Dan) |
| Fin (¿qué pregunta responde?) | No lo declara | ¿Qué lado tiene esta figura? ¿Qué número, elevado a n, da a? |
| Formas iniciales | a y el índice n | a es la forma; n viene del transformador |
| Isologías iniciales | No las declara | a lleva la unidad del foco |
| Transformador | La condición xⁿ = a | Reformar la potencia hacia la base |
| Transformación | Encontrar x | Reformar, no transformar: va de la forma final de la potencia a una de sus iniciales |
| Isología final | xⁿ = a, dentro de la definición | El igual como condición (H4) |
| Forma final | "Una" raíz | Un conjunto de candidatas: dos en los reales, n en los complejos |
| Isología de fin | No la hay en la definición | La raíz principal: el fin confina a una candidata |

**Encaje:** encaja con costo. La raíz es la reforma de la potencia y su definición es una condición, no una construcción; para dar una sola forma final hace falta un fin que confine, y la definición no lo trae.

## 4. Qué pierde y cómo se recupera

| ¿Conserva o pierde? | Qué pierde | Cómo se recupera | Camino | Patrón |
| --- | --- | --- | --- | --- |
| Conserva, la raíz principal sobre a ≥ 0 | Nada: es inyectiva | Elevar a n | Invertir | |
| Hereda la pérdida de la potencia | El signo que la potencia borró: 9 viene de 3 y de −3 | Tomar todas las candidatas y elegir con una condición de fuera | Elegir entre candidatas | PR-3, PR-10 |
| En los complejos | La fase: cuál de los n vértices del polígono | Una medición de fase o la continuidad | Elegir entre candidatas | PR-3 |
| Sin forma en el sistema | √2 en los racionales; √−1 en los reales | Ampliar los números: irracionales, complejos | Agregar una forma (TR-01) | nuevo |

## 5. Dualidades

- **Las que declara la definición o sus axiomas:** Bombelli (1572) nombra el par "más de menos" y "menos de menos" para √−n y −√−n, con sus reglas de producto. Euler (1748) declara que la raíz da valores "multiformes".
- **Las que leemos nosotros:** la raíz positiva y la negativa como un par que nace de la misma potencia; real e imaginario, que aparecen al pedir la raíz de un negativo (Q7). La raíz principal no reconcilia el par: elige un lado. Lectura nuestra.

## 6. Huecos

- **Del operador:** la definición no decide cuál raíz (Euler, 1748, decide por la positiva); √2 sin forma racional (tradición pitagórica, aritmetica.md); √−1 sin forma real hasta los complejos (Bombelli, 1572); las raíces de una quíntica existen y en general no se escriben con radicales (Abel, 1824, según algebra.md).
- **Del MGT que muestra:** H4 (el igual como condición: la definición es una ecuación); H6 y Q13 (existir sin forma escribible); Q7 (elegir la raíz principal es elegir un lado de una dualidad); el fin dentro de la definición de un operador, que el MGT solo pone al final de la línea: por nombrar.

## 7. Para conversar con Dan

1. ¿La raíz principal es el fin confinando, o una forma que la aritmética agregó a la definición?
2. Si la raíz es reformar, ¿el MGT debe tener operadores definidos solo como reforma de otro, sin transformación propia?
3. ¿El par 3 y −3 es una dualidad en el sentido de Q7, o solo dos candidatas?

## Fuentes

- Primarias: Euclides, *Elementos*, libro VII, ed. D. E. Joyce (trad. Heath): https://mathcs.clarku.edu/~djoyce/java/elements/bookVII/bookVII.html. Euler, *Introductio*, cap. VI, §97, latín y trad. I. Bruce: https://www.17centurymaths.com/contents/euler/introductiontoanalysisvolone/ch6vol1.pdf
- De referencia: Encyclopedia of Mathematics, "Root": https://encyclopediaofmath.org/wiki/Root. J. Miller, "Earliest Uses of Symbols of Operation" (Rudolff, Descartes, Girard, Rolle): https://mathshistory.st-andrews.ac.uk/Miller/mathsym/operation/. J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (R)", ROOT y RADIX: https://mathshistory.st-andrews.ac.uk/Miller/mathword/r/. MacTutor, "Rafael Bombelli": https://mathshistory.st-andrews.ac.uk/Biographies/Bombelli/
