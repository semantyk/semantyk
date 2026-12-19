# MGT: potencia (aⁿ)

2026-12-16 · Dan · MGT v0.10

En su definición original, una potencia es un número hecho de factores iguales: el cuadrado es igual por igual, y el cubo, igual por igual otra vez por igual. El exponente como número que se escribe llegó después.

## 1. Definición original

| Quién | Cuándo | Obra | Qué declaró |
| --- | --- | --- | --- |
| Euclides | c. 300 a. C. | *Elementos*, libro VII, def. 16 a 19 | Número plano y sólido, con sus "lados"; número cuadrado y número cubo |
| Stifel | 1544 | *Arithmetica integra* | La palabra *exponens* |
| Descartes | 1637 | *La Géométrie* | La notación a2, a3, solo para enteros positivos |
| Wallis | 1656 | *Arithmetica infinitorum* | Habla de "índices" fraccionarios y sugiere los negativos, sin escribirlos |
| Newton | 1676 | Carta a Oldenburg | Primeros exponentes negativos y fraccionarios en notación moderna |
| Euler | 1748 | *Introductio*, cap. VI, §96 a 97 | El exponente como variable; a⁰ = 1 |

> "A square number is equal multiplied by equal, or a number which is contained by two equal numbers." (Euclides, VII, def. 18, traducción de Heath; no leí el griego.)
>
> Un número cuadrado es igual multiplicado por igual, o un número contenido por dos números iguales.

> "aa ou a2 pour multiplier a par soi-même; et a3 pour le multiplier encore une fois par a, et ainsi à l'infini" (Descartes, 1637, citado por Cajori).
>
> aa o a2 para multiplicar a por sí mismo; y a3 para multiplicarlo otra vez por a, y así al infinito.

- **Definición vigente:** aⁿ para todo exponente real o complejo, con a⁰ = 1. La cambiaron Wallis y Newton (exponentes negativos y fraccionarios, 1656 a 1676) y Euler (1748, el exponente como variable). Euler advierte que con exponente fraccionario la potencia tiene varios valores, "cum radicum extractio semper valores multiformes producat", y toma solo el valor positivo para que sea una función de un solo valor.
- **0⁰:** Cauchy (1821, *Cours d'analyse*) la puso en su tabla de formas indeterminadas junto a 0/0 e ∞ − ∞; Libri (década de 1830) defendió 0⁰ = 1; Knuth (1992) sostiene que debe valer 1 como expresión y que queda indeterminada como forma de límite.
- **Signo:** el exponente elevado es de Descartes (1637). Chuquet (1484) ya escribía números elevados, con otro sentido.

## 2. Qué dice la definición y qué no

- **Dice:** un número contenido por dos (o tres) números iguales; esos números son sus "lados" (def. 16 y 17). El cuadrado y el cubo son figuras.
- **No dice:** que el número de factores sea a su vez un número que se opera (Descartes, 1637); que exista a⁰, a⁻ⁿ o a^(1/n) (Wallis, Newton, Euler); que a⁰ = 1 (Euler, 1748); qué vale 0⁰ (Cauchy, 1821, frente a Libri). Nada de esto es la definición de Euclides.

## 3. En el MGT

Lo que dice la definición va en la columna "Definición"; lo que corresponde al MGT es lectura nuestra.

| Componente | Definición (fuente) | Lectura nuestra |
| --- | --- | --- |
| Foco | El número es "una multitud compuesta de unidades" (VII, def. 2) | La unidad (Dan) |
| Fin (¿qué pregunta responde?) | No lo declara | ¿Qué número es la figura de lado a? |
| Formas iniciales | El lado (Euclides); la base y el exponente (desde Descartes) | En Euclides solo a es forma; el exponente vive en el nombre (cuadrado, cubo) |
| Isologías iniciales | No las declara | a lleva la unidad del foco; n cuenta factores y no tiene unidad |
| Transformador | Multiplicar igual por igual | Con n fijo, x ↦ xⁿ; con a fijo, x ↦ aˣ |
| Transformación | Multiplicar a por sí mismo | Aplicar ese transformador |
| Isología final | "Es igual a" | El signo igual |
| Forma final | El número cuadrado o cubo | aⁿ |
| Isología de fin | No la hay | Euclides la da como figura: área y volumen |

**Encaje:** encaja con costo. El exponente pasó de ser parte del transformador (el nombre "cuadrado") a forma inicial escrita (Descartes) y a variable (Euler); el MGT no fija cuándo una forma deja de ser transformador (H3, Q8).

## 4. Qué pierde y cómo se recupera

| ¿Conserva o pierde? | Qué pierde | Cómo se recupera | Camino | Patrón |
| --- | --- | --- | --- | --- |
| Pierde, con base y exponente como formas iniciales | Cuál par fue: 2⁴ = 4² = 16 | Guardar uno de los dos | Guardar antes | PR-10 |
| Pierde, con n par fijo y base entera | El signo: 3² = (−3)² = 9 | Raíz principal más una condición de fuera | Elegir entre candidatas | PR-3 |
| Conserva, con n impar fijo | Nada en los reales | La raíz n-ésima | Invertir | |
| Conserva, con a > 0, a ≠ 1 fijo | Nada en los reales | El logaritmo de base a | Invertir | |
| Pierde todo, con a = 1 o a = 0 | Todo el exponente: 1ⁿ = 1 | Volver a la forma de antes | Ninguno desde la forma final | PR-12 |

Tiene dos inversas porque sus formas iniciales no se intercambian: la raíz recupera la base y el logaritmo el exponente (aritmetica.md, sección 3).

## 5. Dualidades

- **Las que declara la definición o sus axiomas:** plano y sólido, cuadrado y cubo (Euclides); Euler, con base negativa, valores "positivos y negativos alternadamente" (§99).
- **Las que leemos nosotros:** base y exponente; aⁿ y a⁻ⁿ = 1/aⁿ, que intercambia lo grande y lo pequeño. Con a > 1, aˣ tiende a 0 cuando x → −∞ y a ∞ cuando x → +∞, y en el centro, a⁰ = 1, está la unidad (Q1). Lectura nuestra.

## 6. Huecos

- **Del operador:** 0⁰ sin valor único (Cauchy, 1821; Libri, década de 1830; Knuth, 1992). Base negativa con exponente fraccionario: Euler (1748, §99) dice que la potencia toma valores reales e imaginarios. Arriba de la potencia, la escalera se queda sin inversas de uso común (aritmetica.md, A3).
- **Del MGT que muestra:** H3 y Q8 (el exponente cambia de transformador a forma); H2 y Q11 (a¹ = a no distingue nada nuevo); Q1 (0 e ∞ en los dos extremos de aˣ); el fin que decide 0⁰ (aritmetica.md, sección 4).

## 7. Para conversar con Dan

1. ¿a⁰ = 1 es el foco que reaparece, la unidad cuando no se multiplica nada?
2. En Euclides el exponente es un nombre y en Euler una variable: ¿cuál de las dos lecturas quieres que el MGT tome como la del operador?
3. ¿0⁰ lo decide el fin, o es un hueco del operador que el MGT debe nombrar?

## Fuentes

- Primarias: Euclides, *Elementos*, libro VII, ed. D. E. Joyce (trad. Heath): https://mathcs.clarku.edu/~djoyce/java/elements/bookVII/bookVII.html. Euler, *Introductio*, cap. VI, latín y trad. I. Bruce: https://www.17centurymaths.com/contents/euler/introductiontoanalysisvolone/ch6vol1.pdf. D. Knuth, "Two notes on notation" (1992): https://arxiv.org/abs/math/9205211
- De referencia: J. Miller, "Earliest Uses of Symbols of Operation" (Chuquet, Descartes, Wallis, Newton, con citas de Cajori): https://mathshistory.st-andrews.ac.uk/Miller/mathsym/operation/. J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (E)", EXPONENT: https://mathshistory.st-andrews.ac.uk/Miller/mathword/e
