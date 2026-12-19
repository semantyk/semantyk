# MGT: condicional material (→)

2026-12-16 · Dan · MGT v0.10

El condicional material toma un antecedente y un consecuente y da la proposición que es falsa solo cuando el antecedente es verdadero y el consecuente falso. Su definición tiene rivales desde la Antigüedad.

## 1. Definición original

| Quién | Cuándo | Obra | Qué declaró |
| --- | --- | --- | --- |
| Filón el Dialéctico | Alumno de Diodoro (fecha no verificada) | Sexto Empírico, *Contra los lógicos* 2.113–114 | El condicional es falso cuando y solo cuando su antecedente es verdadero y su consecuente falso |
| Diodoro Crono | c. 315–284 a. C. | Sexto Empírico, *Contra los lógicos* 2.115–117 | Es verdadero si no fue ni es posible que el antecedente sea verdadero y el consecuente falso |
| Crisipo | c. 280–207 a. C. | Diógenes Laercio VII.73 | Es verdadero cuando lo contradictorio del consecuente es incompatible con el antecedente |
| Frege | 1879 | *Begriffsschrift* | De las cuatro posibilidades de A y B, el condicional afirma que no se da la tercera (A negado y B afirmado, donde B es el antecedente) sino alguna de las otras tres |
| Whitehead y Russell | 1910 | *Principia Mathematica* | "p implica q" es la proposición de que no-p o q es verdadera: la implicación material |

> "a conditional is false when and only when its antecedent is true and its consequent false" (Filón, según la Stanford Encyclopedia; el texto griego de Sexto no lo leí)
>
> Un condicional es falso cuando y solo cuando su antecedente es verdadero y su consecuente falso.

- **Definición vigente:** la de Filón. *Principia* (1910) la definió como ¬p ∨ q y la llamó implicación material; Post (1921) y Wittgenstein (1921) la dejaron como tabla. La intuicionista la cambió: una demostración de A → B es una construcción que transforma cualquier demostración de A en una demostración de B (Heyting, en una carta de 1930 y en 1934; BHK).
- **Signo:** Peano usó una C invertida y en 1898 la cambió por ⊃, que tomó *Principia*; → lo usó por primera vez Hilbert (1922).

## 2. Qué dice la definición y qué no

- **Dice:** solo excluye un caso, antecedente verdadero y consecuente falso (Filón, Frege, *Principia*).
- **No dice:**
  - Que el antecedente cause el consecuente o tenga que ver con él. Eso lo pedían Diodoro (necesidad) y Crisipo (incompatibilidad), con definiciones distintas del mismo conector.
  - Que con antecedente falso el condicional "no aplique": según Filón es verdadero.
  - Que sea A ≤ B. Es una lectura del orden F < V que coincide con la tabla; no está en la definición original.

## 3. En el MGT

| Componente | Definición (fuente) | Lectura nuestra |
| --- | --- | --- |
| Foco | Lo que afirman antecedente y consecuente | El valor de verdad de cada uno |
| Fin (¿qué pregunta responde?) | No lo declara | ¿Falla que se dé A sin B? |
| Formas iniciales | Antecedente y consecuente, con papeles distintos | Dos formas iniciales no intercambiables |
| Isologías iniciales | La valuación de cada uno | Conformar cada uno con el foco |
| Transformador | El conector "si …, …" | El operador; en BHK, el propio condicional es un transformador (sección 6) |
| Transformación | Excluir un caso de cuatro (Filón, Frege) | Desenfocar tres casos en uno |
| Isología final | La tabla, fila por fila | El igual |
| Forma final | A → B | Una forma que no afirma ni A ni B |
| Isología de fin | No lo declara | Si al fin le basta que no ocurra A sin B |

**Encaje:** encaja con costo. Pierde información como ∧ y ∨, y además no conmuta: sus dos formas iniciales tienen papeles distintos.

## 4. Qué pierde y cómo se recupera

Tres pares dan V: (V, V), (F, V) y (F, F). Solo (V, F) da F.

| ¿Conserva o pierde? | Qué pierde | Cómo se recupera | Camino | Patrón |
| --- | --- | --- | --- | --- |
| Pierde | Si da V, cuál de los tres pares fue | Guardar las dos entradas; saber A basta solo si A es V | Guardar antes | PR-10 |
| Pierde | Si A es F, todo B da V: la distinción de B se borra | Volver a B | Guardar antes | PR-12, en pequeño |
| Pierde | El vínculo entre A y B que pedían Diodoro y Crisipo | No sale de la tabla: hay que traerlo de fuera | Elegir con información de fuera | Nuevo |
| Si da F | Nada: solo (V, F) da F | Basta la salida | Invertir | Ninguno |

Reformar de B a A es la abducción (sistema.md, sección 4): devuelve candidatos, no la forma inicial.

## 5. Dualidades

- **Las que declara la definición o sus axiomas:** antecedente y consecuente (estoicos); afirmado y negado en cada contenido (Frege).
- **Las que leemos nosotros:** las tres definiciones antiguas no son una dualidad sino tres fronteras para el mismo conector: Filón mide el caso, Diodoro todos los tiempos, Crisipo el vínculo (lectura nuestra).

## 6. Huecos

- **Del operador:** el material no expresa conexión entre A y B; la disputa de Diodoro y Filón ya lo registraba. No verifiqué la crítica moderna de Lewis.
- **Del MGT que muestra:**
  - En BHK, A → B es una construcción que transforma demostraciones: un transformador que es a la vez una forma. Toca Q8 y el patrón 8 de resumen.md.
  - Tres definiciones del mismo signo: el MGT no dice cuál isología hace verdadero un condicional. Es H12 (Q17).

## 7. Para conversar con Dan

1. Para el MGT, ¿"si A, B" debe exigir un vínculo entre A y B, como Crisipo, o basta excluir A sin B, como Filón?
2. En la versión BHK el condicional es un transformador hecho forma: ¿eso responde dónde va el transformador en la línea (Q8)?

## Fuentes

- Stanford Encyclopedia, "Dialectical School" (Filón, Diodoro): https://plato.stanford.edu/entries/dialectical-school/
- Stanford Encyclopedia, "Ancient Logic" (Crisipo): https://plato.stanford.edu/ENTRIES/logic-ancient/
- Stanford Encyclopedia, "Frege's Logic": https://plato.stanford.edu/entries/frege-logic/
- Primarias: *Principia Mathematica*, vol. I (1910): https://gutenberg.org/cache/epub/78050/pg78050-images.html; Frege, *Begriffsschrift* (1879): https://gdz.sub.uni-goettingen.de/download/pdf/PPN538957069/PPN538957069.pdf (no pude leer el texto).
- Stanford Encyclopedia, "The Development of Intuitionistic Logic": https://plato.stanford.edu/entries/intuitionistic-logic-development/
- Elkind y Zach (2023), sobre Peano y ⊃: https://www.arxiv.org/pdf/2012.06072
- Jeff Miller, "Earliest Uses of Symbols of Set Theory and Logic": https://mathshistory.st-andrews.ac.uk/Miller/mathsym/set/
