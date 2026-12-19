# MGT: correspondencias con la teoría de conjuntos

2026-12-16 · Dan · MGT v0.10

Quinta rama del sistema matemático (sistema.md), y la que funda a las otras cuatro: sus números, funciones y espacios se construyen con conjuntos. Dan pidió corresponder sus formas al MGT y detectar sus huecos. Cada correspondencia dice si **encaja**, **encaja con costo** o **no encaja**; donde no encaja, se anota como hueco y no se fuerza.

## 1. Los elementos

| Teoría de conjuntos | MGT | Encaje |
| --- | --- | --- |
| Pertenecer o no: x ∈ A o x ∉ A | Enfocar | Encaja con costo (corregido el 16 dic). ∈ es una relación que supone el conjunto ya formado; el acto que distingue es separar, {x ∈ A : φ(x)} (Zermelo, 1908, Axioma III). La distinción que Dan señaló (15 dic: "esa distinción es justo lo que hacemos con el foco en el MGT") está en separar, no en pertenecer |
| Elemento | Foco | Encaja con costo: cualquier cosa puede ser elemento, incluso un conjunto, y el elemento no dice de qué es, como la unidad (Q10) |
| Conjunto | Forma | Encaja. Un conjunto es solo sus elementos: dos con los mismos elementos son el mismo (extensionalidad) |
| Conjunto vacío, ∅ | La forma sin elementos | Encaja. De él se construyen los números: 0 = ∅, 1 = {∅} (von Neumann, 1923) |
| Universo de discurso (De Morgan, 1846; Boole, 1854) | Lo que el foco deja dentro | Encaja: el complemento de A solo existe dentro de un universo dado |
| La colección de todos los conjuntos, V | Lo más cercano al fondo | No encaja como forma, y eso es lo que muestra: V no es un conjunto (sección 4) |
| Función f: A → B | Transformación | Encaja: cada forma inicial va a una forma final |
| La regla de la función | Transformador | Encaja. Dedekind (1888) definió la función como una ley ("Gesetz") que asigna a cada elemento uno; leerla como el conjunto de sus pares, otra forma (Q8), es posterior, y no verifiqué de quién es (corregido el 16 dic) |
| Biyección | Isología | Encaja: dos conjuntos tienen el mismo tamaño si hay una biyección entre ellos (Cantor) |
| Relación de equivalencia y cociente | Desenfocar | Encaja: junta en una clase lo que el fin no distingue |
| Axiomas (ZFC) | Isologías aceptadas sin transformador | Encaja con costo, como las verdades sin datos (HF-5) |

## 2. Qué operaciones pierden información

| Operación | ¿Conserva información? | Qué pierde | Cómo se recupera |
| --- | --- | --- | --- |
| Unión A ∪ B | Pierde | De qué conjunto venía cada elemento, y si estaba en los dos. Vale para la unión actual, que viene de Jevons (1864); la de Boole (1854) y la de Cantor (1895) eran solo para clases sin elementos en común, y no perdían eso (precisado el 16 dic) | Unión disjunta: marca cada elemento con su origen |
| Intersección A ∩ B | Pierde | Lo que solo estaba en uno | Guardar también A − B y B − A |
| Formar {a, b} | Pierde | El orden y las repeticiones: {a, b} = {b, a} y {a, a} = {a} | Par ordenado, {{a}, {a, b}} (Kuratowski, 1921), y multiconjunto |
| Proyectar A × B sobre A | Pierde | La otra coordenada | Guardar el par, o la otra proyección (PR-5) |
| Cociente por una equivalencia | Pierde | Cuál elemento de la clase era | Elegir un representante; con infinitas clases, eso pide el axioma de elección |
| Imagen por una función que no es inyectiva | Pierde | Cuál forma inicial era | La preimagen da todas las candidatas, como el núcleo (algebra.md) |
| Cardinalidad, \|A\| | Pierde casi todo | Todo menos el tamaño | No se recupera desde el tamaño: solo dice qué conjuntos podrían ser |
| Contar una fila: pasar de ordinal a cardinal | Pierde | El orden | Guardar el ordinal, la fila completa y no solo cuántos (sección 5) |
| Complemento dentro de un universo fijo | Conserva | Nada | Complementar otra vez: cruzar de vuelta, como en Spencer-Brown |
| Biyección | Conserva | Nada | Su inversa |

La unión es la suma de Dan vista en conjuntos: "la disolución de una forma en la otra, sin perder el/los foco(s)". Conserva los elementos y pierde de dónde venía cada uno. La unión disjunta muestra que eso se puede evitar a propósito, cargando el origen con cada elemento (IN-04).

## 3. Las tres dualidades, construidas con pares

Dan nombró tres dualidades: 0 e ∞, positivo y negativo, y la que se representa con i. La teoría de conjuntos construye las dos últimas con la misma forma, un par.

| Dualidad | Cómo se construye | Qué hace el par |
| --- | --- | --- |
| Positivo y negativo | Un entero es una clase de pares de naturales (a, b) que vale a − b; (a, b) y (c, d) son el mismo si a + d = b + c, y el opuesto de (a, b) es (b, a) | El negativo no es una forma nueva: es el mismo par leído al revés |
| Real e imaginario | Un complejo es un par de reales (a, b) (Hamilton, leído en 1833 y 1835, impreso en 1837); i es (0, 1), y el producto es (a, b)(c, d) = (ac − bd, ad + bc). Que multiplicar por i gire un cuarto de vuelta es una consecuencia, no parte de la definición | Las dos coordenadas son independientes; el producto las mezcla |
| 0 e ∞ | 0 es el tamaño de ∅; ℵ₀, el de los naturales, es el menor cardinal infinito; y siempre hay uno mayor, porque el conjunto de las partes de A es más grande que A (Cantor lo probó en el Jahresbericht der DMV, tomo 1, 1890–1891, con las funciones del intervalo [0, 1] en {0, 1}; que valga para todo A y que esas funciones equivalgan a las partes se dijo después; corregido el 16 dic) | No hay un par: hay una escalera de infinitos sin último peldaño |

Los racionales siguen el mismo patrón: un par (a, b) que vale a/b, con b distinto de 0. El 0 vuelve a quedar fuera.

Lo que muestra: dos de las tres dualidades nacen como un par leído de dos maneras, como dice Dan: "Mediante una dualidad que emerge del fondo, emergen dos formas opuestas interdependientes, y a partir de cada una se pueden construir más". La de 0 e ∞ no: en conjuntos no hay un ∞, hay infinitos. El único ∞ de la esfera de Riemann es otra forma, de otra rama (calculo.md).

## 4. El conjunto de todo no existe

Russell encontró en 1901 la paradoja que le escribió a Frege el 16 de junio de 1902: el conjunto de los conjuntos que no se contienen a sí mismos se contiene si y solo si no se contiene. Zermelo (1908) la evitó así: un conjunto solo se separa de otro conjunto que ya existe. La consecuencia, en palabras de la Stanford Encyclopedia: "there cannot be a universal set". La colección de todos los conjuntos, V, solo existe como **clase propia** (von Neumann, 1925; después Bernays y Gödel): contiene, pero no puede ser contenida.

Es lo más cerca que llegan las matemáticas al fondo del MGT: lo que contiene todas las formas no puede ser una de ellas. Cantor lo vio primero: en 1883 escribió que lo absoluto solo puede reconocerse, nunca conocerse, ni siquiera aproximadamente, y en 1899 llamó al sistema de todos los ordinales "una multiplicidad inconsistente, absolutamente infinita" (sección 5). V hereda esa idea como clase propia, pero con nombre y reglas: tiene propiedades, y en ese sentido es forma. La esfera de Riemann tampoco nombra un fondo: su ∞ es un punto más. Quién más ha propuesto algo como el fondo, dentro y fuera de las matemáticas, está en consideraciones.md, Precedentes del fondo sin forma (Q18).

## 5. Ordinales y cardinales

Cantor (1883) separó dos preguntas que en lo finito tienen la misma respuesta: **cuántos hay** (el cardinal) y **en qué lugar de una fila está** (el ordinal). Con tres cosas, "hay 3" y "la tercera" coinciden. Con infinitas, se separan.

- **ω** es el primer ordinal infinito: el lugar que viene después de todos los naturales 0, 1, 2, …
- **ω + 1** es la fila 0, 1, 2, … y después un elemento más, al final. Tiene último.
- **1 + ω** es un elemento y después 0, 1, 2, … El del principio se pierde en la fila, que sigue sin último: es otra vez ω. Por eso 1 + ω = ω, y ω + 1 es mayor que ω.
- **Las dos filas tienen el mismo cardinal, ℵ₀:** hay una biyección entre ellas. Cuentan lo mismo y tienen distinto orden.

En la forma de von Neumann, cada ordinal es el conjunto de los anteriores: 0 = ∅, 1 = {0}, 2 = {0, 1}, …, ω = {0, 1, 2, …}. Y la colección de todos los ordinales no es un conjunto (paradoja de Burali-Forti): es la que Cantor llamó absolutamente infinita (sección 4).

| Teoría de conjuntos | MGT | Encaje |
| --- | --- | --- |
| Ordinal | La forma con su camino: dónde está cada foco en la fila | Encaja |
| Cardinal | La forma final sin camino: cuántos focos hay | Encaja |
| Pasar de ordinal a cardinal | Una transformación que pierde el orden (PR-11) | Encaja |
| 1 + ω = ω, pero ω + 1 ≠ ω | El orden de los pasos cambia la forma final | Encaja: es la dependencia del camino de Q14, sin un límite de por medio |

**Qué significa cada uno, por definición.** La suma de ordinales α + β es la fila α seguida de la fila β (MathWorld, "Ordinal Addition"). No es la suma de cantidades: es poner una fila detrás de otra.

- **ω + 1:** después de todos los naturales viene un elemento más. Ese elemento es nuevo: no tiene anterior inmediato, y la fila ahora tiene último. La forma final es distinta de ω.
- **1 + ω:** el elemento va primero y los naturales detrás. Se renumeran (el nuevo es el 0, el viejo 0 es el 1, …) y la fila es idéntica a ω: hay un isomorfismo de orden entre las dos.

**En el MGT (correspondencia, no parte de la definición):** las formas iniciales son dos filas; la transformación es poner una detrás de otra; la forma final es la fila resultante; la isología es el isomorfismo de orden. 1 + ω = ω es una transformación que pierde información: en la forma final no queda huella de que se agregó algo. ω + 1 la conserva: el agregado queda visible al final. Lo mismo agregado del otro lado deja una forma final distinta, así que el orden de las formas iniciales cambia el resultado (Q14).

Lo que muestra: la cantidad pierde la información del orden, y el ordinal es la forma que la conserva. Es un camino de recuperación que se repite en todos los sistemas: guardar, antes de transformar, la estructura que la transformación descarta (consideraciones.md, Pérdidas y recuperaciones).

## 6. Lo que muestra

1. **Enfocar es la operación primera de las matemáticas:** pertenecer o no pertenecer. Todo lo demás se construye con esa distinción y con el vacío.
2. **La unión es la disolución de Dan.** Conserva los focos y pierde el origen; la unión disjunta lo conserva, marcándolo.
3. **Dos dualidades nacen como un par leído de dos maneras** (positivo y negativo, real e imaginario). La tercera, 0 e ∞, no tiene esa forma en conjuntos.
4. **El fondo no cabe como forma.** V no es un conjunto: lo que contiene todas las formas no es una de ellas.
5. **La cantidad pierde el orden.** Dos filas con el mismo cardinal pueden tener distinto ordinal; el ordinal guarda lo que el cardinal descarta.
6. **Los axiomas no deciden todo.** La hipótesis del continuo (Cantor, 1878) no se puede probar ni refutar con los axiomas de ZFC (Gödel la mostró consistente en 1938, con la monografía en 1940; Cohen, 1963, su negación). Decidirla pide un axioma más, y no hay acuerdo sobre cuál.

## 7. Huecos

### Del MGT

- **H13. El fondo como lo que no puede ser forma.** El MGT dice que el fondo no tiene forma, pero no dice si se puede razonar sobre él. La teoría de conjuntos lo hace con V: le da nombre y reglas sin hacerla conjunto. Falta saber si el fondo del MGT es como V, una clase que contiene sin ser contenida, o si ni eso (Q18).
- **H14. Dentro de qué se distingue.** El complemento de A necesita un universo; sin él, "lo que no es A" no es una forma. El MGT enfoca desde el fondo, pero no dice si enfocar necesita un universo, como el complemento, ni quién lo da: el foco o el fin (Q18).
- **H3, más evidencia.** La función es la regla y también un conjunto de pares: la transformación es una forma (Q8).

### De la teoría de conjuntos (huecos de diseño)

- **S1. Formar libremente se contradice** (Russell). La solución restringe qué se puede formar.
- **S2. No hay conjunto universal** ni, por eso, complemento absoluto.
- **S3. La hipótesis del continuo no se decide** con los axiomas de ZFC.
- **S4. El axioma de elección da formas que no se pueden construir.** Con él, una bola se parte en finitas piezas que se rearman en dos bolas iguales a la primera (Banach y Tarski, 1924).
- **S5. La fundación prohíbe que un conjunto se contenga a sí mismo,** y deja fuera la autorreferencia. Los conjuntos sin fundación (Aczel, 1988) la devuelven con otra forma.

## 8. Revisión contra las definiciones originales (16 dic)

Dan pidió no inventar propiedades: usar cada forma como fue declarada y no agregarle significado. Revisé cada definición de esta rama con fuentes (al final). En las tablas, la columna de la teoría de conjuntos es la definición; la columna MGT es una correspondencia nuestra, y no dice nada nuevo del sistema.

**Coinciden con la definición:** extensionalidad y separación (Zermelo, 1908); ordinales como el conjunto de los anteriores (von Neumann, 1923); suma de ordinales y 1 + ω = ω < ω + 1; ℵ₀ como el menor cardinal infinito; clases propias, que no pueden ser elemento de nada (von Neumann, 1925; Bernays; Gödel, 1940); par ordenado de Kuratowski (1921); paradoja de Russell (1901, carta a Frege del 16 de junio de 1902); Banach y Tarski (1924); Aczel (1988).

**Corregido, porque agregaba o no coincidía:**

| Decía | Dice ahora | Por qué |
| --- | --- | --- |
| Las partes de un complejo son "interdependientes" | Son coordenadas independientes; el producto las mezcla | En la definición de Hamilton el par es libre; la palabra era nuestra |
| Multiplicar por i gira un cuarto de vuelta, como parte de la definición | Es una consecuencia del producto | No está en la definición |
| ℵ₀, el tamaño "del primer conjunto infinito" | El de los naturales, el menor cardinal infinito | "Primer conjunto" no está definido |
| Cantor, 1891, con las partes de A | Jahresbericht der DMV, tomo 1 (1890–1891), con las funciones de [0, 1] en {0, 1} | Corregido dos veces: la primera corrección decía "1892, con funciones de A" y "es equivalente"; Cantor lo hizo con [0, 1], y la equivalencia con las partes es posterior |
| La hipótesis del continuo "se elige" | Decidirla pide un axioma más, sin acuerdo | Nadie la declara elegible; eso era nuestro |
| Gödel, 1940 | Anunciado en 1938, monografía en 1940 | Fecha del resultado |
| El ápeiron "no tiene propiedades" (consideraciones.md) | Sí las tiene en las fuentes | Ver Precedentes del fondo sin forma |

**Lecturas nuestras que siguen y quedan marcadas como correspondencia:** pertenecer = enfocar; V = lo más cercano al fondo; ordinal = forma con su camino; axiomas = isologías sin transformador. Ninguna es propiedad de la teoría de conjuntos.

**Un dato para el foco:** Peano empezó sus axiomas en 1 (1889) y no en 0; el 0 aparece en el *Formulario*. Coincide con Dan, "el foco es la unidad", pero es un hecho de la historia, no una prueba.

## Fuentes

- Stanford Encyclopedia of Philosophy, "Russell's Paradox": https://plato.stanford.edu/entries/russell-paradox/
- Stanford Encyclopedia of Philosophy, "Set Theory" (axiomas de ZFC, extensionalidad, Banach–Tarski, ordinales de von Neumann): https://plato.stanford.edu/entries/set-theory/
- Wikipedia, "Continuum hypothesis" (Cantor, Gödel, Cohen): https://en.wikipedia.org/wiki/Continuum_hypothesis
- Trinity College Dublin, "Hamilton's theory of Conjugate Functions, or Algebraic Couples": https://www.maths.tcd.ie/pub/HistMath/People/Hamilton/Couples.html
- Trinity College Dublin, notas "Integers and rationals" (enteros y racionales como pares): https://www.maths.tcd.ie/~stalker/22C00/notes/8.7-integers-and-rationals.html
- Wikipedia, "Ordinal number" (Cantor, 1883; 1 + ω = ω; von Neumann; Burali-Forti): https://en.wikipedia.org/wiki/Ordinal_number
- Wikipedia, "Absolute infinite", y Stanford Encyclopedia of Philosophy, "The Early Development of Set Theory" (Cantor, 1883 y 1899): https://en.wikipedia.org/wiki/Absolute_infinite y https://plato.stanford.edu/entries/settheory-early/
- Stanford Encyclopedia of Philosophy, "Zermelo's Axiomatization of Set Theory": https://plato.stanford.edu/entries/zermelo-set-theory/
- Stanford Encyclopedia of Philosophy, "The Continuum Hypothesis" (Gödel, 1938): https://plato.stanford.edu/entries/continuum-hypothesis/
- MathWorld, "Ordinal Addition": https://mathworld.wolfram.com/OrdinalAddition.html
- Encyclopedia of Mathematics, "Peano axioms" (Peano empezó en 1): https://encyclopediaofmath.org/wiki/Peano_axioms
- MacTutor, "William Rowan Hamilton" (pares de reales, 1833): https://mathshistory.st-andrews.ac.uk/Biographies/Hamilton/
- OEIS Wiki, "Universe of discourse" (De Morgan, 1846; Boole, 1854): https://oeis.org/wiki/Universe_of_discourse
