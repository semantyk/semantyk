# MGT: conjunto potencia (𝒫(A))

2026-12-16 · Dan · MGT v0.10

El conjunto potencia de A es el conjunto de todas las partes de A. Cantor no lo definió: trabajó con funciones de valores 0 y 1; la existencia del conjunto de las partes la puso Zermelo como axioma.

## 1. Definición original

| Quién | Cuándo | Obra | Qué declaró |
| --- | --- | --- | --- |
| Cantor | 1890–91 (vol. 1 del *Jahresbericht der DMV*, pp. 75–78) | "Über eine elementare Frage der Mannigfaltigkeitslehre" | Sea L el intervalo de 0 a 1 y M el conjunto de las funciones f(x) que solo toman los valores 0 y 1: M tiene potencia mayor que L, y las potencias no tienen máximo |
| Cantor | 1895 | "Beiträge zur Begründung der transfiniten Mengenlehre", §4 | La Belegung de N con M: una ley que asigna a cada elemento de N uno de M; su conjunto, (N \| M), tiene cardinal aᵇ |
| Zermelo | 1908 | "Untersuchungen über die Grundlagen der Mengenlehre I", Axioma IV | A cada conjunto T le corresponde un conjunto UT con todas las partes de T y solo ellas |

> "Jeder Menge T entspricht eine zweite Menge UT, welche alle Untermengen von T und nur solche als Elemente enthält." (Zermelo, 1908, Axioma IV, citado en Wikipedia alemana)
>
> A cada conjunto T le corresponde un segundo conjunto UT, que contiene como elementos todas las partes de T y solo ellas.

- **Definición vigente:** 𝒫(A) = {X : X ⊆ A}, cuya existencia da el axioma de las partes de ZF. Coincide con Zermelo. Difiere de Cantor: él usó funciones de A en {0, 1}, y que eso equivalga a las partes es una lectura posterior (la Stanford Encyclopedia lo llama "equivalente").
- **Signo:** Zermelo escribe UT. El nombre Potenzmenge aparece en el rótulo del Axioma IV, según la cita; **no verifiqué** que sea de Zermelo ni quién introdujo 𝒫.

## 2. Qué dice la definición y qué no

- **Dice:** UT existe y sus elementos son exactamente las partes de T. Cantor dice, por otro camino, que hay más funciones de valores 0 y 1 sobre L que puntos en L.
- **No dice:** cuáles son las partes de un conjunto infinito, ni cuántas. Cuántas partes tiene ℕ en la escala de los alefs es la hipótesis del continuo (Cantor, 1878), que ZFC no decide (Gödel, 1938; Cohen, 1963; conjuntos.md). Que Zermelo supusiera el conjunto de las partes "plenamente determinado" se lo atribuye la Stanford Encyclopedia a un texto suyo de 1930.

## 3. En el MGT

| Componente | Definición (fuente) | Lectura nuestra |
| --- | --- | --- |
| Foco | Los elementos de A | El mismo foco, visto desde todos los cortes |
| Fin (¿qué pregunta responde?) | No lo declara | ¿De cuántas maneras se puede enfocar dentro de A? |
| Formas iniciales | El conjunto T | Una forma |
| Isologías iniciales | x ∈ T | Qué es cada elemento en T |
| Transformador | No lo nombra: el axioma solo afirma que existe | Cada parte es una separación posible (Axioma III) |
| Transformación | Pasar de T a UT | Enfocar de todas las maneras a la vez |
| Isología final | X ∈ UT si y solo si X ⊆ T | El igual entre "ser elemento de la forma final" y "ser parte de la inicial" |
| Forma final | UT, con ∅ y T entre sus elementos | Todos los enfoques, desde el que no deja nada hasta el que no corta |
| Isología de fin | No aplica | No aplica |

**Encaje:** encaja con costo. La transformación existe por axioma, sin transformador que la construya; para un conjunto infinito, el MGT tendría una forma final cuyo contenido la teoría no fija. Leer las partes como "todos los enfoques" es nuestro.

## 4. Qué pierde y cómo se recupera

| ¿Conserva o pierde? | Qué pierde | Cómo se recupera | Camino | Patrón |
| --- | --- | --- | --- | --- |
| Conserva | Nada: T es la unión de UT | Invertir con el Axioma V de Zermelo: SUT = T | Invertir | Nuevo: una transformación que agrega distinciones sin perder |
| Pierde (en Cantor) | Pasar de las funciones a su cardinal deja solo el tamaño | Volver a las funciones | Guardar antes | PR-11 |

Ilustración mínima: 𝒫({a, b}) = {∅, {a}, {b}, {a, b}}, y la unión de esos cuatro devuelve {a, b}.

## 5. Dualidades

- **Las que declara la definición o sus axiomas:** los dos valores de Cantor, 0 y 1, que para cada elemento deciden si entra o no.
- **Las que leemos nosotros:** ∅ y T como los dos extremos de los enfoques, nada y todo; dentro y fuera, uno por elemento.

## 6. Huecos

- **Del operador:** no se puede emparejar A con sus partes (Cantor): las partes siempre son más. El tamaño de las partes de ℕ no lo deciden los axiomas.
- **Del MGT que muestra:** existir sin forma escribible (H6, Q13): hay más partes de ℕ que descripciones finitas, así que casi ninguna se puede escribir (deducción nuestra desde Cantor, 1890–91, no leída en una fuente); el fondo que no cabe como forma (H13, Q18); que una transformación pueda conservar todo y aun así resignificar, sin hueco nombrado (Q6, Q11).

## 7. Para conversar con Dan

1. ¿Las partes de A son "todos los enfoques posibles" de A, o enfocar es algo que no cabe en una lista?
2. Que los enfoques de A nunca quepan en A, ¿dice algo de tu hipótesis de que el fondo es lo más importante?
3. ¿Los dos valores de Cantor, 0 y 1, son tu dualidad dentro y fuera, o una forma más?

## Fuentes

- Cantor, 1890–91, traducción en Stony Brook, MAT 336: https://math.stonybrook.edu/~tony/archive/336f06/cantor/cantor.html; registro: https://eudml.org/doc/144383
- Cantor, 1895, trad. francesa de Marotte, §4: https://fr.wikisource.org/wiki/Sur_les_fondements_de_la_th%C3%A9orie_des_ensembles_transfinis/Premier_article
- Zermelo, 1908, Axiomas III, IV y V, citados en Wikipedia alemana, "Zermelo-Mengenlehre": https://de.wikipedia.org/wiki/Zermelo-Mengenlehre; registro: https://eudml.org/doc/158344
- Stanford Encyclopedia of Philosophy, "The Early Development of Set Theory" (Cantor, 1892, funciones en {0, 1}): https://plato.stanford.edu/entries/settheory-early/
- Stanford Encyclopedia of Philosophy, "Zermelo's Axiomatization of Set Theory": https://plato.stanford.edu/entries/zermelo-set-theory/
