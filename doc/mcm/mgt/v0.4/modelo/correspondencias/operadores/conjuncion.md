# MGT: conjunción (∧)

2026-12-16 · Dan · MGT v0.10

La conjunción toma dos proposiciones y da la que afirma las dos a la vez. Es verdadera solo cuando ambas lo son.

## 1. Definición original

| Quién | Cuándo | Obra | Qué declaró |
| --- | --- | --- | --- |
| Estoicos | s. III a. C. | Sexto Empírico, Diógenes Laercio VII | Proposición no simple formada con el conector "tanto … como …", con dos conyuntos |
| Boole | 1847 y 1854 | *Mathematical Analysis of Logic*; *Laws of Thought* | El producto xy es la clase de lo que es a la vez X e Y: la intersección |
| Whitehead y Russell | 1910 | *Principia Mathematica*, vol. I | El producto lógico p . q afirma p y q conjuntamente; se define a partir de la negación y la disyunción |
| Heyting | 1930 | *Die formalen Regeln der intuitionistischen Logik* | Introduce el signo ∧ |

> "the proposition asserting p and q conjunctively, that is, asserting that both p and q are true" (*Principia*, 1910, introducción; las letras p y q se perdieron en la copia digital que leí)
>
> La proposición que afirma p y q conjuntamente, es decir, que afirma que tanto p como q son verdaderas.

- **Definición vigente:** A ∧ B es verdadera si y solo si A y B lo son. En la intuicionista, una demostración de A ∧ B consiste en una demostración de A y una demostración de B (BHK). La vigente coincide con la estoica y con la de Boole en lo que dice; cambia el soporte: Boole hablaba de clases, *Principia* de proposiciones, BHK de demostraciones.
- **Signo:** el punto p . q es de *Principia* (1910); ∧ aparece por primera vez en Heyting (1930). La ley xx = x ya la había formulado Leibniz (Stanford Encyclopedia).

## 2. Qué dice la definición y qué no

- **Dice:** las dos a la vez (estoicos, *Principia*); la intersección (Boole); las dos demostraciones juntas (BHK).
- **No dice:**
  - Que el orden no importe. Es un teorema, no parte de la definición estoica ni de la de *Principia*.
  - Que ∧ sea mín(A, B). Es una lectura del orden V > F, propia de las lógicas de grados (Zadeh, 1965); no la verifiqué en la fuente original.
  - Que sea dual de ∨. Es una propiedad que se demostró después (sección 5).

## 3. En el MGT

| Componente | Definición (fuente) | Lectura nuestra |
| --- | --- | --- |
| Foco | Lo que afirman A y B | El valor de verdad de cada una |
| Fin (¿qué pregunta responde?) | No lo declara | ¿Se dan las dos? |
| Formas iniciales | Dos proposiciones; dos clases en Boole | Dos formas iniciales, ninguna es el transformador (Dan, Q8: en a + b las dos son formas iniciales) |
| Isologías iniciales | La valuación de cada una | Conformar cada forma con el foco |
| Transformador | El conector "tanto … como …"; el producto | El operador |
| Transformación | Multiplicar (Boole); afirmar conjuntamente (*Principia*) | Juntar dos distinciones en una sola |
| Isología final | El igual de z = xy | El igual |
| Forma final | A ∧ B | Una distinción nueva: lo que está en las dos |
| Isología de fin | No lo declara | Si basta saber que las dos se dan, o el fin necesita saber cuál falló |

**Encaje:** encaja con costo. La forma final resignifica a las iniciales, pero pierde información: cuando da falso no dice cuál de las dos falló.

## 4. Qué pierde y cómo se recupera

Tres pares distintos dan la misma salida: (V, F), (F, V) y (F, F) dan F. Solo (V, V) da V.

| ¿Conserva o pierde? | Qué pierde | Cómo se recupera | Camino | Patrón |
| --- | --- | --- | --- | --- |
| Pierde | Si da F, cuál de los tres pares fue | Llevar las entradas junto con la salida | Guardar antes lo que se pierde | PR-10 |
| Pierde | Si una entrada es F, la otra deja de importar: en Boole, x · 0 = 0 | Volver al paso anterior | Guardar antes lo que se pierde | PR-12, en pequeño |
| Pierde | El orden de las entradas | No se recupera desde la salida | Guardar antes | PR-9 |
| Si da V | Nada: solo (V, V) da V | Basta la salida | Invertir | Ninguno |

En BHK no pierde: la demostración de A ∧ B es el par de demostraciones, y de él salen las dos (lectura nuestra: es el par ordenado de PR-9).

## 5. Dualidades

- **Las que declara la definición o sus axiomas:** ninguna en la definición estoica ni en la de Boole. La que hoy se enseña, ¬(A ∧ B) ≡ ¬A ∨ ¬B, es una ley demostrada después; su autoría y año no los verifiqué.
- **Las que leemos nosotros:** el valor V es un punto (un solo par lo produce) y el valor F es un terreno (tres pares). La conjunción reparte las entradas de forma desigual entre sus dos salidas, y en eso es la dual de la disyunción (lectura nuestra).

## 6. Huecos

- **Del operador:** la clásica no expresa en qué se apoya la verdad de cada conyunto; BHK lo expresa como demostraciones.
- **Del MGT que muestra:**
  - Una transformación que pierde en una salida y conserva en la otra: el MGT dice si se pierde, no dónde. Es Q15.
  - El cero que borra la otra entrada (x · 0 = 0) es el mismo de PR-12, pero local: el MGT no distingue borrar todo de borrar una entrada. Por nombrar.

## 7. Para conversar con Dan

1. Cuando una conjunción da falso, ¿el MGT debería exigir que la forma final diga cuál de las dos falló?
2. ¿La versión BHK, que guarda las dos demostraciones, es la conjunción que el MGT quiere como transformación sin pérdida?

## Fuentes

- Primarias: Whitehead y Russell, *Principia Mathematica*, vol. I (1910), en Project Gutenberg: https://gutenberg.org/cache/epub/78050/pg78050-images.html (leí la introducción; los símbolos se perdieron en la copia).
- Stanford Encyclopedia, "Ancient Logic": https://plato.stanford.edu/ENTRIES/logic-ancient/
- Stanford Encyclopedia, "George Boole" y "The Algebra of Logic Tradition": https://plato.stanford.edu/entries/boole/ y https://plato.stanford.edu/entries/algebra-logic-tradition/
- Stanford Encyclopedia, "Intuitionism in the Philosophy of Mathematics": https://plato.stanford.edu/entries/intuitionism/
- Jeff Miller, "Earliest Uses of Symbols of Set Theory and Logic": https://mathshistory.st-andrews.ac.uk/Miller/mathsym/set/
