# MGT: unión (∪)

2026-12-16 · Dan · MGT v0.10

La unión de A y B es la clase de lo que está en A o en B. Nació como una operación solo para clases que no comparten miembros, y después se volvió total.

## 1. Definición original

| Quién | Cuándo | Obra | Qué declaró |
| --- | --- | --- | --- |
| Boole | 1847 y 1854 | *The Mathematical Analysis of Logic*; *The Laws of Thought*, cap. II | x + y junta dos clases, y "y" u "o" entre ellas implican que son distintas: solo vale para clases disjuntas |
| Jevons | 1864 | *Pure Logic* | Cambia la suma de Boole por la unión sin restricción, el "o" inclusivo (lo propuso a Boole en una carta de 1863) |
| Dedekind | 1888 | *Was sind und was sollen die Zahlen?*, §8 | 𝔐(A, B, C, …): una cosa es elemento "cuando y solo cuando es elemento de alguno de los sistemas" |
| Peano | 1888 y 1889 | *Calcolo geometrico*; *Arithmetices principia* | El signo ∪, leído "vel": a ∪ b es la clase de los individuos que son a o b |
| Cantor | 1895 | "Beiträge zur Begründung der transfiniten Mengenlehre", §1 | (M, N, P, …), la reunión de conjuntos "que no tienen ningún elemento común" |
| Zermelo | 1908 | "Untersuchungen über die Grundlagen der Mengenlehre I", Axioma V | Para cada conjunto T existe ST, con todos los elementos de los elementos de T |

> "imply that those classes are quite distinct, so that no member of one is found in another" (Boole, 1854, cap. II)
>
> Implican que esas clases son del todo distintas, de modo que ningún miembro de una está en la otra.

- **Definición vigente:** A ∪ B = {x : x ∈ A o x ∈ B}, para cualesquiera A y B. Difiere de Boole y de Cantor, que la definían solo para clases disjuntas; el cambio a total es de Jevons (1864), seguido por Peirce (1867), Dedekind (1888) y Peano (1889). En ZF, A ∪ B se obtiene del par {A, B} y del Axioma V de Zermelo, que une los elementos de un conjunto de conjuntos.
- **Signo:** ∪, de Peano en *Calcolo geometrico* (1888), según Cajori (vol. 2, p. 298), citado por Miller. El signo grande para la unión de muchas clases, Peano en el *Formulario*, tomo V (1908).

## 2. Qué dice la definición y qué no

- **Dice:** pertenece a la unión lo que pertenece a alguna de las clases (Dedekind; Peano). En Boole y Cantor, además, que las clases no se tocan.
- **No dice:** que A ∪ A = A, que A ∪ ∅ = A, ni que ∪ y ∩ sean duales; son leyes del álgebra de clases. El vacío ni siquiera cabía en Dedekind, que lo excluyó (§2). La lectura de Dan, "la disolución de una forma en la otra, sin perder el/los foco(s)" (conjuntos.md), es nuestra.

## 3. En el MGT

| Componente | Definición (fuente) | Lectura nuestra |
| --- | --- | --- |
| Foco | Los elementos | Las unidades que no se pierden al unir |
| Fin (¿qué pregunta responde?) | No lo declara | ¿Qué hay en una o en otra? |
| Formas iniciales | A y B (o los elementos de T) | Dos formas sobre el mismo universo |
| Isologías iniciales | x ∈ A, x ∈ B | Qué es cada elemento en cada forma |
| Transformador | El "o" (vel) | Juntar |
| Transformación | Formar la clase de lo que está en alguna | Agregar (glosario: "unir"), que desenfoca la frontera entre A y B |
| Isología final | La extensionalidad: A ∪ B es la clase con esos elementos y ninguno más | El igual |
| Forma final | A ∪ B | Una forma sin la frontera interna |
| Isología de fin | No aplica | No aplica |

**Encaje:** encaja con costo. Es agregar, pero la forma final no agrega ningún elemento: solo quita una frontera. Si eso es una "distinción nueva sobre el foco", como pide el MGT, es dudoso (Q6).

## 4. Qué pierde y cómo se recupera

| ¿Conserva o pierde? | Qué pierde | Cómo se recupera | Camino | Patrón |
| --- | --- | --- | --- | --- |
| Pierde | El reparto: {1, 2} ∪ {3} y {1} ∪ {2, 3} dan {1, 2, 3} | Marcar el origen antes: la unión disjunta, que era la definición de Boole y Cantor | Guardar antes | PR-10, PR-2 |
| Pierde (solo la vigente) | Qué estaba en las dos: {1, 2} ∪ {2} = {1, 2} ∪ ∅ | Guardar también A ∩ B | Guardar antes | PR-10 |
| Pierde | Con A ∪ B y A, B es cualquiera entre (A ∪ B) − A y A ∪ B | Tomar todas las candidatas y elegir con un dato de fuera | Elegir entre candidatas | PR-10 |

La unión original de Boole y Cantor perdía menos: como las clases no se tocaban, no había nada en las dos que olvidar.

## 5. Dualidades

- **Las que declara la definición o sus axiomas:** ninguna. La dualidad entre ∪ y ∩ es un teorema del álgebra de clases; **no verifiqué** quién la enunció primero.
- **Las que leemos nosotros:** unir y separar como desenfocar y enfocar la frontera entre A y B.

## 6. Huecos

- **Del operador:** no hay unión de todo: la unión de todos los conjuntos sería el conjunto universal, que no existe en Zermelo (conjuntos.md, sección 4).
- **Del MGT que muestra:** cuándo juntar es resignificar (Q6); el neutro ∅ y la idempotencia A ∪ A = A, una transformación que no distingue nada nuevo (H2, Q11); que una operación nazca parcial y se vuelva total, por nombrar.

## 7. Para conversar con Dan

1. ¿Tu "disolución sin perder los focos" es la unión de Boole, que no juntaba clases que se tocan, o la de Jevons, que sí?
2. Si unir solo quita una frontera y no agrega elementos, ¿es agregar o es desenfocar?

## Fuentes

- Boole, *An Investigation of the Laws of Thought*, 1854, cap. II: https://www.gutenberg.org/files/15114/15114-pdf.pdf
- Stanford Encyclopedia of Philosophy, "The Algebra of Logic Tradition" (Boole 1847, Jevons 1863 y 1864, Peirce 1867): https://plato.stanford.edu/entries/algebra-logic-tradition/
- Dedekind, trad. Beman, 1901, §§2 y 8: https://www.gutenberg.org/files/21016/21016-pdf.pdf
- Peano, *Arithmetices principia*, 1889 (facsímil y OCR): https://archive.org/details/arithmeticespri00peangoog
- Cantor, 1895, trad. francesa de Marotte, §1: https://fr.wikisource.org/wiki/Sur_les_fondements_de_la_th%C3%A9orie_des_ensembles_transfinis/Premier_article
- Zermelo, 1908, Axioma V, citado en Wikipedia alemana, "Zermelo-Mengenlehre": https://de.wikipedia.org/wiki/Zermelo-Mengenlehre; registro: https://eudml.org/doc/158344
- Miller, "Earliest Uses of Symbols of Set Theory and Logic": https://mathshistory.st-andrews.ac.uk/Miller/mathsym/set/
