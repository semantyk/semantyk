# MGT: bicondicional (↔)

2026-12-16 · Dan · MGT v0.10

El bicondicional toma dos proposiciones y da la que es verdadera cuando las dos tienen el mismo valor. Dentro del lenguaje calcula lo que, fuera de él, la equivalencia afirma.

## 1. Definición original

| Quién | Cuándo | Obra | Qué declaró |
| --- | --- | --- | --- |
| Frege | 1879 | *Begriffsschrift* | La identidad de contenido (≡), primitiva, cumple algo parecido al papel del bicondicional (Stanford Encyclopedia); no es una conectiva entre valores |
| Whitehead y Russell | 1910 | *Principia Mathematica* | Dos proposiciones son "equivalentes" cuando p implica q y q implica p; ≡ se define, no es primitivo |
| Becker | 1933 | *Die Aristotelische Theorie der Möglichkeitsschlüsse* | Usa por primera vez el signo ↔ (Miller) |

> "Two propositions p and q are said to be "equivalent" when p implies q and q implies p" (*Principia*, 1910, introducción; las letras se perdieron en la copia que leí)
>
> Se dice que dos proposiciones p y q son "equivalentes" cuando p implica q y q implica p.

- **Definición vigente:** A ↔ B es verdadera si A y B son las dos verdaderas o las dos falsas (IEP). Es la de *Principia* leída como tabla, después de Post y Wittgenstein (1921). La vigente separa la conectiva ↔, que da una proposición, de la equivalencia lógica A ≡ B, que dice que A ↔ B es válida (sistema.md, sección 11).
- **Signo:** ≡ en *Principia* (1910); ↔ en Becker (1933); ⇔ en Bourbaki (1954).

## 2. Qué dice la definición y qué no

- **Dice:** implicación en los dos sentidos (*Principia*); mismo valor (vigente).
- **No dice:**
  - Que A y B signifiquen lo mismo. Basta que coincidan en valor; dos verdades sin relación dan V.
  - Que la identidad de contenido de Frege sea el ↔ moderno. Frege la usó para contenidos y nombres; la Stanford Encyclopedia solo dice que cumple "algo parecido" a ese papel.
  - Que sea 1 − (A ⊕ B). Es una igualdad que se cumple con las tablas, no parte de la definición.

## 3. En el MGT

| Componente | Definición (fuente) | Lectura nuestra |
| --- | --- | --- |
| Foco | Lo que afirman A y B | El valor de verdad de cada una |
| Fin (¿qué pregunta responde?) | No lo declara | ¿Coinciden? |
| Formas iniciales | Dos proposiciones | Dos formas iniciales intercambiables |
| Isologías iniciales | La valuación de cada una | Conformar cada una con el foco |
| Transformador | La doble implicación | El operador |
| Transformación | Comparar los dos valores | Preguntar si dos formas caen del mismo lado de la distinción |
| Isología final | La tabla | El igual |
| Forma final | A ↔ B, una proposición | Una isología vuelta forma: el igual llevado dentro del lenguaje |
| Isología de fin | No lo declara | Si al fin le basta saber que coinciden, sin saber en qué valor |

**Encaje:** encaja con costo. Como transformación pierde un bit de dos. Como forma es singular: es la única conectiva que dice lo mismo que una isología, y por eso confunde los niveles si no se separan ↔ y ≡ (sistema.md, sección 11).

## 4. Qué pierde y cómo se recupera

(V, V) y (F, F) dan V; (V, F) y (F, V) dan F. Cada salida tiene exactamente dos pares.

| ¿Conserva o pierde? | Qué pierde | Cómo se recupera | Camino | Patrón |
| --- | --- | --- | --- | --- |
| Pierde | En qué valor coinciden, o cuál de las dos es la verdadera | Guardar una entrada: con A y A ↔ B, B queda determinada | Guardar antes | PR-10 |
| Pierde | Si tienen que ver entre sí | No sale de la tabla | Elegir con información de fuera | Nuevo (el mismo que en condicional.md) |

A diferencia de ∧, ∨ y →, pierde lo mismo en las dos salidas: cada una junta dos pares.

## 5. Dualidades

- **Las que declara la definición o sus axiomas:** los dos sentidos de la implicación (*Principia*).
- **Las que leemos nosotros:** ↔ y ⊕ son la misma distinción leída de dos maneras: coinciden y difieren. Una es la negación de la otra y pierden lo mismo (lectura nuestra; resumen.md, patrón 10).

## 6. Huecos

- **Del operador:** no expresa por qué coinciden A y B. Para eso hace falta la equivalencia lógica, que vive fuera del lenguaje (A ≡ B si y solo si ⊨ A ↔ B).
- **Del MGT que muestra:**
  - El MGT tiene un solo nombre, isología, para el igual que se afirma (≡) y para el que se calcula (↔). La lógica los separa. Toca H4 (el igual como condición): por nombrar.
  - Una forma final que es una isología: el MGT no dice si una isología puede ser forma final de otro MGT. Por nombrar.

## 7. Para conversar con Dan

1. ¿El MGT quiere distinguir el igual que se calcula (↔, da verdadero o falso) del igual que se afirma (≡, se cumple o no)?
2. ¿Una isología puede ser la forma final de otro MGT, como A ↔ B es la forma final de comparar A y B?

## Fuentes

- Primarias: *Principia Mathematica*, vol. I (1910): https://gutenberg.org/cache/epub/78050/pg78050-images.html
- Stanford Encyclopedia, "Frege's Logic": https://plato.stanford.edu/entries/frege-logic/
- Stanford Encyclopedia, "The Notation in Principia Mathematica" (lista de conectivas ∨, ⊃, ∼, ≡): https://plato.stanford.edu/Entries/pm-notation/
- Internet Encyclopedia of Philosophy, "Propositional Logic": https://iep.utm.edu/propositional-logic-sentential-logic/
- Jeff Miller, "Earliest Uses of Symbols of Set Theory and Logic": https://mathshistory.st-andrews.ac.uk/Miller/mathsym/set/
