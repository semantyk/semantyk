# MGT: de qué depende cada sistema

2026-12-16 · Dan · propuesta, sin reorganizar nada

Dan (16 dic): "Tal vez podemos detectar la base común, tal vez lógica, ZFC u otro, y empezar por ahí, y a partir de eso detectar huecos y correspondencias". Este mapa responde de qué depende cada sistema ya correspondido. Reorganizar las carpetas espera su sí.

## La cadena usual

| Paso | Cómo se construye | Fuente |
| --- | --- | --- |
| Lenguaje natural | Es el metalenguaje donde se escriben las reglas de todo lo demás. No está formalizado | — |
| Lógica de primer orden | Sintaxis y reglas de deducción | Frege (1879) |
| ZFC | "Formally, ZFC is a one-sorted theory in first-order logic." | Wikipedia, ZFC |
| Números naturales | El ordinal de von Neumann ω "can also be thought of as the set of natural numbers" | Wikipedia, ZFC |
| Enteros, racionales, reales, complejos | Construcciones dentro de ZFC: ℤ por pares de naturales (Grothendieck), ℝ por cortes de Dedekind o sucesiones de Cauchy | Ya en matematica/ |
| Cálculo, álgebra lineal | Sobre ℝ y ℂ | Ya en matematica/ |

"Virtually all mathematical theorems today can be formulated as theorems of set theory." (Wikipedia, "Foundations of mathematics")

## El círculo en la base

La lógica no queda sola abajo. Su semántica, lo que hace verdadera una oración, se define con conjuntos: "A structure is a set together with interpretations of each of the symbols", y "model theory is itself formalised within Zermelo–Fraenkel set theory" (Wikipedia, "Model theory").

- **ZFC se escribe en lógica.**
- **La verdad de la lógica se define con conjuntos.**
- **Las dos descansan en el lenguaje natural,** que nadie formalizó.

Es el mismo hueco que Dan señaló al formalizar el MGT: depender de otro sistema.

## Las otras bases

| Base | Qué es | Relación con ZFC | Fuente |
| --- | --- | --- | --- |
| ETCS (Lawvere, 1964) | Conjuntos como estructuras, no como colecciones de elementos | "The resulting theory is weaker than ZFC"; con el esquema de reemplazo es equivalente | Wikipedia, ETCS |
| Topos | Objetos de la teoría de categorías que sirven de base | — | Wikipedia, "Foundations of mathematics" |
| Teoría de tipos y fundamentos univalentes (HoTT) | Tipos en lugar de conjuntos; una demostración es un programa (Curry–Howard) | "Type theoretic foundations have become more common than set-theoretic ones for use in proof assistants" | Wikipedia, "Foundations of mathematics" |
| *Laws of Form* | Solo la distinción | Su álgebra primaria equivale al cálculo proposicional (Schwartz, 1981) | leyes-de-la-forma/ |
| Nāgārjuna | No es una base: niega que haya una | — | nagarjuna/ |

Las tres primeras siguen usando lógica. Ninguna base formal evita el lenguaje natural.

## Propuesta: por dónde empezar

1. **La distinción** (*Laws of Form*): es la forma más primitiva que comparten todos. No supone números, conjuntos ni proposiciones.
2. **La lógica proposicional y de primer orden:** es la base más compartida. Ya está en logica/.
3. **ZFC:** de ella salen los números y casi toda la matemática. Ya está en matematica/conjuntos.md.
4. **Derivar hacia abajo:** cada construcción histórica (von Neumann, Grothendieck, Dedekind) ya es una cadena de MGT. Se corresponde una vez, con lo que pierde, y los sistemas de abajo heredan la correspondencia en lugar de rehacerla.

Así no se trabaja doble: cada operador se corresponde en el nivel donde se define por primera vez. Lo que cada sistema tiene de propio (los límites del cálculo, la raíz compleja) se corresponde en su propio archivo.

Nāgārjuna queda fuera de la cadena: dice cómo tratar cualquier base, no es una de ellas.

Fuentes: Wikipedia, "Zermelo–Fraenkel set theory": https://en.wikipedia.org/wiki/Zermelo%E2%80%93Fraenkel_set_theory · Wikipedia, "Foundations of mathematics": https://en.wikipedia.org/wiki/Foundations_of_mathematics · Wikipedia, "Model theory": https://en.wikipedia.org/wiki/Model_theory · Wikipedia, "Elementary Theory of the Category of Sets": https://en.wikipedia.org/wiki/Elementary_Theory_of_the_Category_of_Sets
