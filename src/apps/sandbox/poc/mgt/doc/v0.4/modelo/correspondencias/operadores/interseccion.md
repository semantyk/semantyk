# MGT: intersección (∩)

2026-12-16 · Dan · MGT v0.10

La intersección de A y B es la clase de lo que está a la vez en A y en B. Boole la escribió como un producto; Dedekind no la admitía cuando no había nada en común.

## 1. Definición original

| Quién | Cuándo | Obra | Qué declaró |
| --- | --- | --- | --- |
| Boole | 1847 y 1854 | *The Mathematical Analysis of Logic*; *The Laws of Thought*, cap. II | El producto xy: si x son "cosas blancas" e y "ovejas", xy son "ovejas blancas"; xy = yx y x² = x |
| Dedekind | 1888 | *Was sind und was sollen die Zahlen?*, §17 | La Gemeinheit 𝔊(A, B, C, …), el sistema de los elementos comunes; si no los hay, "el símbolo 𝔊(A, B, C, …) no tiene sentido" |
| Peano | 1888 y 1889 | *Calcolo geometrico*; *Arithmetices principia* | El signo ∩, leído "et": a ∩ b, o ab, es la clase de los individuos que son a la vez a y b. Con Λ, la clase sin individuos |

> "a ∩ b, sive ab, est classis individuis constituta quae eodem tempore sunt a et b" (Peano, 1889, sección IV; OCR corregido en los signos)
>
> a ∩ b, o ab, es la clase formada por los individuos que a la vez son a y b.

- **Definición vigente:** A ∩ B = {x : x ∈ A y x ∈ B}, siempre definida; si no hay elementos comunes, vale ∅. Difiere de Dedekind, que excluyó el sistema vacío (§2) y dejó sin sentido la intersección sin elementos. Peano (1889, con Λ) y Zermelo (1908, con el conjunto nulo del Axioma II) la vuelven total. En ZF, A ∩ B sale del axioma de separación sobre A.
- **Signo:** ∩, de Peano en *Calcolo geometrico* (1888), según Cajori citado por Miller. Peano admite también la yuxtaposición ab, que es la notación de Boole. El término alemán Durchschnitt, de Cantor: **no verificado**.

## 2. Qué dice la definición y qué no

- **Dice:** pertenece a la intersección lo que pertenece a todas (Dedekind; Peano). Boole declara además dos leyes: el orden no importa (xy = yx) y repetir no cambia nada (x² = x).
- **No dice:** que A ∩ ∅ = ∅, que ∩ se distribuya sobre ∪, ni que A ∩ B = ∅ signifique "no comparten nada" como forma; son leyes y lecturas posteriores, y en Dedekind ese caso ni existe.

## 3. En el MGT

| Componente | Definición (fuente) | Lectura nuestra |
| --- | --- | --- |
| Foco | Los elementos | Lo que es a la vez de dos formas |
| Fin (¿qué pregunta responde?) | No lo declara | ¿Qué es a la vez A y B? |
| Formas iniciales | A y B | Dos formas sobre el mismo universo |
| Isologías iniciales | x ∈ A, x ∈ B | Qué es cada elemento en cada forma |
| Transformador | El "y" (et) | Exigir las dos marcas |
| Transformación | Formar la clase de lo común | Enfocar la extensión: menos elementos, cada uno con más marcas |
| Isología final | La extensionalidad | El igual |
| Forma final | A ∩ B | La forma compartida |
| Isología de fin | No aplica | No aplica |

**Encaje:** encaja con costo. La forma final es "lo compartido", que el glosario asocia a desenfocar (*¿qué comparten?*), pero como clase es más estrecha y más precisa, lo que el glosario llama enfocar. En el ejemplo de Boole, "ovejas blancas" son menos cosas y se dicen con más palabras. Las dos lecturas valen a la vez, una en extensión y otra en marcas, y el MGT no distingue entre ellas.

## 4. Qué pierde y cómo se recupera

| ¿Conserva o pierde? | Qué pierde | Cómo se recupera | Camino | Patrón |
| --- | --- | --- | --- | --- |
| Pierde | Lo que solo estaba en uno: {1, 2} ∩ {2, 3} y {2, 5} ∩ {2} dan {2} | Guardar A − B y B − A | Guardar antes | PR-10 |
| Pierde | Con A y A ∩ B, B es cualquiera que contenga A ∩ B y no toque el resto de A | Tomar todas las candidatas y elegir con un dato de fuera | Elegir entre candidatas | PR-10 |
| Pierde todo | A ∩ ∅ = ∅ para todo A | No se recupera desde la forma final | Volver al paso anterior | PR-12 |

## 5. Dualidades

- **Las que declara la definición o sus axiomas:** ninguna. Boole declara leyes, no pares opuestos.
- **Las que leemos nosotros:** ∩ y ∪ como lo compartido y lo juntado; extensión y marcas, que se mueven en sentido contrario.

## 6. Huecos

- **Del operador:** en Dedekind no existe cuando no hay nada en común; para darle siempre un valor hizo falta el vacío. La intersección de una familia vacía no está definida en ZF, porque sería el universo.
- **Del MGT que muestra:** si buscar lo compartido (IS-02, el cero compartido) enfoca o desenfoca, por nombrar; el vacío como forma final que borra las distinciones (H2, Q11); dentro de qué universo se distingue (H14, Q18).

## 7. Para conversar con Dan

1. Lo que A y B comparten, ¿lo lees como enfocar (menos elementos, más precisos) o como desenfocar (lo común a los dos)?
2. Dedekind no admitía la intersección vacía y Peano sí, con Λ. ¿El vacío de A ∩ B es una forma, o es que el MGT no tiene nada que decir ahí?

## Fuentes

- Boole, *An Investigation of the Laws of Thought*, 1854, cap. II: https://www.gutenberg.org/files/15114/15114-pdf.pdf
- Stanford Encyclopedia of Philosophy, "The Algebra of Logic Tradition" (Boole, 1847: el producto como intersección): https://plato.stanford.edu/entries/algebra-logic-tradition/
- Dedekind, trad. Beman, 1901, §§2 y 17: https://www.gutenberg.org/files/21016/21016-pdf.pdf
- Peano, *Arithmetices principia*, 1889, sección IV "De classibus": https://archive.org/details/arithmeticespri00peangoog
- Zermelo, 1908, citado en Stanford Encyclopedia of Philosophy, "Zermelo's Axiomatization of Set Theory": https://plato.stanford.edu/entries/zermelo-set-theory/
- Miller, "Earliest Uses of Symbols of Set Theory and Logic": https://mathshistory.st-andrews.ac.uk/Miller/mathsym/set/
