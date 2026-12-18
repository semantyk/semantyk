# MGT: logaritmo (log)

2026-12-16 · Dan · MGT v0.10

Napier definió el logaritmo como una correspondencia entre dos movimientos: uno que crece por partes iguales y otro que decrece en proporción, en el mismo tiempo. Lo definió antes de que existiera la notación de exponentes; la lectura como inversa de la potencia es de Euler.

## 1. Definición original

| Quién | Cuándo | Obra | Qué declaró |
| --- | --- | --- | --- |
| Napier | 1614 | *Mirifici Logarithmorum Canonis Descriptio*, libro I, def. 6 | El logaritmo de un seno, con dos puntos en movimiento; el del seno total es cero |
| Bürgi | 1620 | *Arithmetische und Geometrische Progress Tabulen* | Dos progresiones correspondientes: aritmética en rojo, geométrica en negro, razón 1.0001 |
| Napier y Briggs | 1615 a 1617 | *Logarithmorum chilias prima* (1617) | log 1 = 0; Briggs, base 10 (*Arithmetica logarithmica*, 1624) |
| Euler | 1748 | *Introductio*, cap. VI, §102 | Si aᶻ = y, z es el logaritmo de y; la base debe ser mayor que 1 |

> "The Logarithme therefore of any sine is a number very nearly expressing the line, which increased equally in the mean time, whiles the line of the whole sine decreased proportionally into that sine, both motions being equal-timed, and beginning equally swift." (Napier, trad. de E. Wright, 1616; no leí el latín de 1614.)
>
> El logaritmo de cualquier seno es, pues, un número que expresa casi exactamente la línea que creció por partes iguales mientras la línea del seno total decrecía en proporción hasta ese seno, con los dos movimientos en el mismo tiempo y empezando con la misma velocidad.

> "iste autem valor ipsius z, quatenus tanquam functio ipsius y spectatur, vocari solet Logarithmus ipsius y." (Euler, 1748, §102)
>
> Este valor de z, en cuanto se mira como función de y, suele llamarse el logaritmo de y.

- **Definición vigente:** la inversa de la exponencial, como en Euler (1748). Difiere de la de Napier en tres cosas: es una función de números y no de senos; su cero está en la unidad y no en el seno total (Napier y Briggs lo cambiaron, 1615 a 1617); y en los complejos tiene infinitos valores (Euler, escrito en 1747, publicado en 1751).
- **Signo:** Log., en la traducción de Wright (1616) y en Kepler (1624); log sin punto, Oughtred (1647); l, Euler (1748); ln, Stringham (1893). La palabra une *logos*, razón, y *arithmos*, número (MAA).

## 2. Qué dice la definición y qué no

- **Dice:** dos movimientos con la misma velocidad inicial y el mismo tiempo; uno crece en progresión aritmética y el otro decrece en progresión geométrica. El logaritmo es el número que corresponde a cada seno.
- **No dice:** que sea inversa de una potencia (Euler, 1748); qué base tiene (Briggs eligió 10; Euler pide base mayor que 1); que log 1 = 0 (Napier y Briggs); qué es el logaritmo de un negativo (Leibniz: imaginario; Johann Bernoulli: igual al del positivo; Euler: infinitos valores, uno solo real si el número es positivo). Nada de esto es la definición de Napier.

## 3. En el MGT

Lo que dice la definición va en la columna "Definición"; lo que corresponde al MGT es lectura nuestra.

| Componente | Definición (fuente) | Lectura nuestra |
| --- | --- | --- |
| Foco | El seno, una línea (Napier); los números (Euler) | En Napier, la línea; en Euler, la unidad |
| Fin (¿qué pregunta responde?) | "Ayudas para el cálculo" (Kepler sobre Bürgi) | ¿Qué exponente da y? ¿Qué suma reemplaza este producto? |
| Formas iniciales | El seno (Napier); y y la base a (Euler) | y es la forma; la base viene del transformador |
| Isologías iniciales | El seno total vale 10⁷ (Napier, en latín) | La escala que da unidad a la línea |
| Transformador | La correspondencia entre las dos progresiones | Reformar la potencia hacia el exponente (Euler) |
| Transformación | Leer en la tabla el número que corresponde | Reformar |
| Isología final | "Expresa casi exactamente la línea" | Napier la declara aproximada |
| Forma final | El logaritmo | Un número sin unidad |
| Isología de fin | El producto se vuelve suma | Lectura nuestra, desde el uso de las tablas |

**Encaje:** encaja con costo. En Napier y Bürgi el logaritmo es una isología entre dos series, no una transformación; Euler lo volvió la reforma de la potencia. El MGT no nombra que una isología se vuelva transformador: por nombrar.

## 4. Qué pierde y cómo se recupera

| ¿Conserva o pierde? | Qué pierde | Cómo se recupera | Camino | Patrón |
| --- | --- | --- | --- | --- |
| Conserva, sobre los positivos y con base fija | Nada: es biyección con los reales | La potencia de la misma base | Invertir | |
| Pierde la base, si no se guarda | log₂ 8 = log₃ 27 = 3 | Guardar la base | Guardar antes | PR-10 |
| En los complejos | Cuál de los infinitos logaritmos (Euler, 1751) | Tomar todos y elegir uno con una condición de fuera | Elegir entre candidatas | PR-10 |
| Sin valor | log 0: no hay exponente que dé 0 | Llevar al límite: tiende a −∞ | Llevar al extremo | PR-1 |

## 5. Dualidades

- **Las que declara la definición o sus axiomas:** crecer por partes iguales y decrecer en proporción (Napier); progresión aritmética y geométrica, números rojos y negros (Bürgi). La controversia de Leibniz y Johann Bernoulli sobre los negativos es otra, que Euler disuelve con infinitos valores.
- **Las que leemos nosotros:** producto y suma; el neutro 1 que pasa a 0 y el absorbente 0 que pasa a −∞ (Q11). El logaritmo traslada la dualidad de 0 e ∞ a la de −∞ y +∞, con la unidad en el centro (Q1). Lectura nuestra.

## 6. Huecos

- **Del operador:** log 0 sin valor; los negativos, sin logaritmo real (Euler, 1748, §103) y con infinitos complejos (Euler, 1751); la base es una elección, no una propiedad (Briggs, base 10).
- **Del MGT que muestra:** Q1 y Q11 (el logaritmo intercambia neutros y absorbentes); H3 y Q8 (la base: forma o transformador); la isología que se vuelve transformador, de Napier a Euler: por nombrar.

## 7. Para conversar con Dan

1. Napier puso el cero del logaritmo en el seno total y Briggs en la unidad: ¿eso es mover el foco?
2. ¿Tomamos como definición del logaritmo la de Napier, una isología, o la de Euler, una reforma?

## Fuentes

- Primarias: Napier, *Descriptio*, trad. de E. Wright (1616), ed. I. Bruce: https://www.17centurymaths.com/contents/napier/rbonnapier.pdf. Euler, *Introductio*, cap. VI, §102 a 103: https://www.17centurymaths.com/contents/euler/introductiontoanalysisvolone/ch6vol1.pdf. Euler, E168, trad. al inglés: https://old.maa.org/sites/default/files/images/upload_library/1/Langton-e168.pdf y ficha: https://scholarlycommons.pacific.edu/euler-works/168
- De referencia: MacTutor, "Henry Briggs": https://mathshistory.st-andrews.ac.uk/Biographies/Briggs/ y "Jost Bürgi": https://mathshistory.st-andrews.ac.uk/Biographies/Burgi/. MAA Convergence, sobre Bürgi: https://old.maa.org/node/117602 y sobre Napier: https://maa.org/node/117601. J. Miller, "Earliest Uses of Function Symbols": https://mathshistory.st-andrews.ac.uk/Miller/mathsym/functions
