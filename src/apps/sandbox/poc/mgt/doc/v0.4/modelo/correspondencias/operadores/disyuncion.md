# MGT: disyunción inclusiva (∨)

2026-12-16 · Dan · MGT v0.10

La disyunción inclusiva toma dos proposiciones y da la que es verdadera cuando al menos una lo es, también cuando lo son las dos. No es la disyunción original: la primera que se definió fue la exclusiva.

## 1. Definición original

| Quién | Cuándo | Obra | Qué declaró |
| --- | --- | --- | --- |
| Estoicos | s. III a. C. | Sexto Empírico, Diógenes Laercio VII | Disyunción exclusiva y no veritativo-funcional: verdadera cuando necesariamente exactamente uno de los disyuntos lo es. Estoicos posteriores agregaron una inclusiva, también no veritativo-funcional |
| Abelardo | s. XII | | Parece ser el primero en distinguir con claridad la exclusiva de la inclusiva (IEP) |
| Boole | 1847 y 1854 | *MAL*; *Laws of Thought* | x + y es la unión solo si las clases no tienen elementos comunes; si no, es "ininterpretable" |
| Jevons | 1863 (carta a Boole); 1864 | *Pure Logic* | Propone que + sea la unión sin restricción, el "o inclusivo"; Boole lo rechaza |
| Whitehead y Russell | 1910 | *Principia Mathematica* | La disyunción es primitiva, junto con la negación |

> "addition [...] should be replaced by the more natural 'inclusive or' (or 'union')" (Jevons a Boole, 1863, según la Stanford Encyclopedia)
>
> La suma debería sustituirse por el más natural "o inclusivo" (o "unión").

- **Definición vigente:** A ∨ B es falsa solo si las dos son falsas. La fijó Jevons en 1864 contra la de Boole. En la intuicionista, una demostración de A ∨ B es una demostración de A o una demostración de B (BHK): la demostración dice cuál.
- **Signo:** Peano usó siempre ∪ y nunca ∨. El primer uso de ∨ para la disyunción está en manuscritos de Russell y de Whitehead de 1903; el primero publicado, en Russell, "The Theory of Implication" (1906). Elkind y Zach (2023) dan el crédito a los dos y descartan que venga del latín *vel*.

## 2. Qué dice la definición y qué no

- **Dice:** al menos una (Jevons, *Principia*); una u otra, con la demostración de cuál (BHK).
- **No dice:**
  - Que sea A + B − AB. Es una fórmula que expresa el ∨ con la suma restringida de Boole; Elkind y Zach atribuyen a Boole (1847) la forma x + y − xy = 1 para "o X o Y". No es la definición de Jevons, que cambió el significado de +.
  - Que ∨ sea máx(A, B). Lectura del orden V > F; no la verifiqué en la fuente original.
  - Que A ∨ ¬A valga siempre. Es un teorema clásico que el intuicionismo rechaza.

## 3. En el MGT

| Componente | Definición (fuente) | Lectura nuestra |
| --- | --- | --- |
| Foco | Lo que afirman A y B | El valor de verdad de cada una |
| Fin (¿qué pregunta responde?) | No lo declara | ¿Se da al menos una? |
| Formas iniciales | Dos proposiciones; dos clases en Boole y Jevons | Dos formas iniciales |
| Isologías iniciales | La valuación de cada una | Conformar cada forma con el foco |
| Transformador | La unión sin restricción (Jevons) | El operador |
| Transformación | Juntar dos clases | Desenfocar la frontera entre las dos |
| Isología final | El igual | El igual |
| Forma final | A ∨ B | Lo que está en una o en otra |
| Isología de fin | No lo declara | Si al fin le basta que alguna se dé |

**Encaje:** encaja con costo. Es una transformación que desenfoca: junta dos distinciones y deja de decir de cuál vino la verdad.

## 4. Qué pierde y cómo se recupera

Tres pares dan V: (V, V), (V, F) y (F, V). Solo (F, F) da F.

| ¿Conserva o pierde? | Qué pierde | Cómo se recupera | Camino | Patrón |
| --- | --- | --- | --- | --- |
| Pierde | Si da V, cuál de los tres pares fue | Llevar las entradas junto con la salida, o tomar las tres candidatas y elegir con información de fuera | Guardar antes, o elegir entre candidatas | PR-10 |
| Pierde | Cómo se repartía la verdad entre las dos | Otra medición de una de las partes | Elegir entre candidatas | PR-2 |
| Si da F | Nada: solo (F, F) da F | Basta la salida | Invertir | Ninguno |

En BHK no se pierde cuál: la demostración lo trae (lectura nuestra: es la unión disjunta, que marca el origen, la recuperación que PR-10 ya nombra).

## 5. Dualidades

- **Las que declara la definición o sus axiomas:** ninguna en Jevons. La de De Morgan con ∧ es una ley demostrada después; autoría y año no verificados aquí.
- **Las que leemos nosotros:** la de Boole y la de Jevons no son dos lados de una dualidad sino dos extensiones de la misma forma: donde las clases no se tocan, la suma de Boole, la unión de Jevons y el o exclusivo coinciden. La disputa de 1863 fue sobre cómo extender esa forma fuera de su terreno (lectura nuestra; ver disyuncion-exclusiva.md).

## 6. Huecos

- **Del operador:** la clásica no expresa cuál disyunto es verdadero; el intuicionismo exige saberlo para afirmar A ∨ B.
- **Del MGT que muestra:**
  - Una forma definida en un terreno (Boole) que dos autores extienden de dos maneras: el MGT dice que una forma vale en su frontera, pero no cómo elegir entre dos extensiones. Toca H5 y Q12.
  - Cuánto se pierde: Q15.

## 7. Para conversar con Dan

1. ¿La suma restringida de Boole, que solo vale donde las clases no se tocan, es la forma compartida de la que salen ∨ y ⊕?
2. Cuando una disyunción es verdadera, ¿el MGT debería guardar cuál disyunto la hizo verdadera, como pide el intuicionismo?

## Fuentes

- Elkind y Zach, "The Genealogy of '∨'", *Review of Symbolic Logic* (2023): https://www.arxiv.org/pdf/2012.06072
- Stanford Encyclopedia, "Ancient Logic": https://plato.stanford.edu/ENTRIES/logic-ancient/
- Stanford Encyclopedia, "George Boole" y "The Algebra of Logic Tradition": https://plato.stanford.edu/entries/boole/ y https://plato.stanford.edu/entries/algebra-logic-tradition/
- Internet Encyclopedia of Philosophy, "Propositional Logic" (Abelardo, *Principia*): https://iep.utm.edu/propositional-logic-sentential-logic/
- Stanford Encyclopedia, "Intuitionism in the Philosophy of Mathematics": https://plato.stanford.edu/entries/intuitionism/
- Jeff Miller, "Earliest Uses of Symbols of Set Theory and Logic": https://mathshistory.st-andrews.ac.uk/Miller/mathsym/set/
