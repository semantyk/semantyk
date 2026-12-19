# MGT: correspondencias con el sistema matemático

2026-12-15 · Dan · MGT v0.10

Primer sistema de pensamiento. Dan pidió corresponder la aritmética al MGT, luego el álgebra, "y así", y que cada sistema de pensamiento tenga su carpeta, con sus correspondencias con los otros. Este es el matemático; el lógico está en ../logica/sistema.md.

## Ramas

| Rama | Archivo | Lo central |
| --- | --- | --- |
| Aritmética | aritmetica.md | El foco es la unidad (Dan); los huecos aparecen al reformar; cada número nuevo llenó una inversa y pagó con otra distinción |
| Álgebra | algebra.md | Resolver es reformar; lo perdido tiene forma exacta: el núcleo |
| Cálculo | calculo.md | El camino guarda lo que la forma final pierde; 0 e ∞ se intercambian por inversión |
| Álgebra lineal | algebra-lineal.md | Perder información tiene medida; cuando no basta, el fin elige |
| Teoría de conjuntos | conjuntos.md | Funda a las otras cuatro. Enfocar es pertenecer o no; dos dualidades nacen como un par; el fondo no cabe como forma |
| Geometría | geometria.md | El punto es lo que no tiene partes: encaja con el foco (Euclides, libro I, def. 1) |

## Lo que muestra el sistema

1. **Cada rama nace de un hueco de la anterior.** El álgebra le da forma a la incógnita que la aritmética no nombra; el cálculo, al extremo que el álgebra no alcanza; el álgebra lineal mide la pérdida que el álgebra solo nombra.
2. **Lo perdido tiene forma, y cada rama la da más exacta:** el resto, el núcleo, la constante + C, el camino, las dimensiones y los valores singulares.
3. **Cada forma nueva paga con otra distinción,** y a veces la escalera se acaba (Hurwitz, Abel).
4. **Cero e infinito se intercambian por inversión;** la dualidad está en la carta, no en la esfera de Riemann.
5. **Ninguna rama toma el fondo como concepto de trabajo.** Lo más cercano tiene propiedades, y en ese sentido es forma: la clase de todos los conjuntos, heredera del Absoluto de Cantor (conjuntos.md). Fuera de las matemáticas sí hay propuestas de un fondo sin forma (consideraciones.md, Precedentes del fondo sin forma).

## Huecos de diseño del sistema

- **Aritmética:** A1 dividir entre cero; A2 indeterminaciones; A3 la escalera de números se acaba.
- **Álgebra:** B1 la quíntica sin radicales; B2 la notación no marca qué pasos pierden información; B3 el cero sin inverso; B4 el límite de Hurwitz.
- **Cálculo:** C1 fundamentos; C2 la intuición falla; C3 series divergentes; C4 0 · ∞, ∞ − ∞ y 0/0; C5 un punto no siempre contiene la forma.
- **Álgebra lineal:** L1 solo lo lineal; L2 no toda transformación tiene una carta simple; L3 mal condicionamiento; L4 dimensión infinita.
- **Teoría de conjuntos:** S1 formar libremente se contradice; S2 no hay conjunto universal; S3 la hipótesis del continuo no se decide; S4 la elección da formas que no se construyen; S5 la fundación deja fuera la autorreferencia.

## Axiomas, dualidades y huecos (16 dic)

Cada rama, con sus axiomas como se declararon, las dualidades que esos axiomas definen y los huecos con su teorema.

| Rama | Axiomas (quién, cuándo) | Dualidades que definen | Huecos |
| --- | --- | --- | --- |
| Aritmética | Dedekind (1888) y Peano (1889, desde el 1): un primer número, el sucesor, que es inyectivo, el primero no es sucesor, e inducción. Presburger (1929): solo suma | Casi ninguna: no hay opuestos ni inversos, y el primer número es un comienzo sin par | Incompleta e indecidible con suma y producto (Gödel, 1931); modelos no estándar (Skolem, 1933). Con solo suma es decidible, pero no expresa la divisibilidad |
| Cuerpo y reales | Weber (1893), Steinitz (1910); Hilbert (1900) agrega la completitud | Dos estructuras, (+, 0, −a) y (·, 1, a⁻¹), unidas solo por la distributiva | El 0 no tiene inverso: si lo tuviera, 1 = 0 · 0⁻¹ = 0, contra 0 ≠ 1. De la misma distributiva salen a · 0 = 0 y −0 = 0 |
| Análisis | Bolzano (1817), Cauchy (1821), Weierstrass (hacia 1861): el límite ε-δ; el axioma del supremo | Supremo e ínfimo; acercarse por la derecha y por la izquierda (0⁺, 0⁻); +∞ y −∞ en los reales extendidos | Las formas indeterminadas 0/0, ∞/∞, 0 · ∞, ∞ − ∞, 0⁰, 1^∞ y ∞⁰: los límites de las partes no fijan el del resultado |
| Álgebra lineal | Peano (1888): espacios vectoriales y mapas lineales; hoy, ocho axiomas | El espacio y su dual V*; el núcleo y la imagen | Rango más nulidad = dimensión: lo que cae en el núcleo se pierde. Solo lo lineal |
| Conjuntos | Zermelo (1908); Fraenkel y Skolem (1922) agregan reemplazo; ZFC | Unión e intersección, ⊆ y ⊇. El vacío no tiene dual: no hay conjunto de todos los conjuntos | La hipótesis del continuo es independiente (Gödel 1938, Cohen 1963); ZFC no prueba su consistencia |

**Lo que muestran los axiomas:**

1. **La aritmética nace sin dualidad.** Los opuestos y los inversos se agregan después, al construir los enteros y los racionales, y cada vez el 0 queda fuera de una de ellas: tiene opuesto, que es él mismo, pero no inverso.
2. **La dualidad 0/∞ no está en ningún axioma.** El ∞ entra por extensión: dos, ±∞, para el orden de los reales extendidos, o uno, sin signo, para la recta proyectiva y la esfera de Riemann, donde x ↦ 1/x intercambia 0 e ∞.
3. **Los huecos aparecen donde una dualidad se rompe:** el 0 sin inverso, el vacío sin universo, la suma decidible frente al producto indecidible.
4. **Multiplicar no es unir.** En conjuntos, el producto de cardinales es el producto cartesiano y la suma es la unión disjunta.

## Operaciones en los bordes: ±0, ±∞ e i (16 dic)

Pregunta de Dan: cómo quedan la resta, la multiplicación, la división, la potencia, la raíz y el logaritmo en los bordes, para ver dualidades, huecos y parches. En los reales, 0⁺ y 0⁻ no son números: son la dirección por la que un límite llega a 0.

| Operación | Reales (límites por un lado) | Recta extendida | Esfera de Riemann | IEEE 754 |
| --- | --- | --- | --- | --- |
| Suma y resta | 0⁺ − 0⁻ → 0⁺; 0⁺ − 0⁺ no tiene dirección | ∞ − ∞ sin definir | ∞ + ∞ y ∞ − ∞ sin definir | (+0) − (+0) = +0; ∞ − ∞ = NaN |
| Multiplicación | 0⁺ · 0⁻ → 0⁻; 0 · ∞ indeterminada | 0 · ∞ sin definir (en medida, 0) | 0 · ∞ sin definir | (+0) · (−0) = −0; 0 · ∞ = NaN |
| División | 1/0⁺ → +∞, 1/0⁻ → −∞; 0/0 indeterminada | a/0 sin definir | z/0 = ∞ si z ≠ 0; 0/0 y ∞/∞ sin definir | 1/±0 = ±∞; 0/0 y ∞/∞ = NaN |
| Potencia | (0⁻)ⁿ cambia de signo con n; 0⁰ indeterminada | — | — | (−0)³ = −0; 0⁰ = 1 e ∞⁰ = 1 |
| Raíz | √ de algo que llega por 0⁻ no existe | — | En los complejos tiene dos valores: hay que elegir una rama | √−0 = −0; √−1 = NaN; √(−1 ± 0i) = ±i |
| Logaritmo | log 0⁺ → −∞; log de 0⁻ no existe | — | Infinitos valores: hay que elegir una rama | log ±0 = −∞; log(−1 ± 0i) = ±πi |

**Huecos** (sin valor): ∞ − ∞, 0 · ∞, 0/0, ∞/∞ y 0⁰ como límites. Son las formas indeterminadas de PR-13: el valor depende del camino.

**Parches** (convenciones que dan valor donde el sistema no lo da):

- 0 · ∞ = 0 en teoría de la medida.
- 0⁰ = 1 e ∞⁰ = 1 en la potencia de IEEE 754.
- (+0) − (+0) = +0 en IEEE 754: el límite no tiene dirección, y la norma elige el signo.
- Un solo ∞ en la esfera, que pierde los signos (PR-14).
- NaN ("no es un número") en IEEE 754: le da una forma a la falta de valor. Leerlo como nombrar el hueco es lectura nuestra.

**Dualidades que aparecen:**

- **Signo:** solo IEEE 754 lo guarda en el 0.
- **0 e ∞:** la división las intercambia.
- **Real e imaginario:** la raíz y el logaritmo de un negativo sacan del eje real.

**Un precedente de los ±0 de Dan:** en IEEE 754, el signo del 0 dice de qué lado del corte de rama se llega. Con él, √(−1 + 0i) = i y √(−1 − 0i) = −i. Kahan lo diseñó así: "Branch Cuts for Complex Elementary Functions, or Much Ado About Nothing's Sign Bit" (1987). Es el mismo uso que los límites laterales: guardar la dirección de llegada.

Las columnas de IEEE 754 se comprobaron corriendo las operaciones (NumPy). Las de la recta extendida y la esfera siguen las definiciones de Wikipedia, cuyas fórmulas no se pudieron leer en la página: son las definiciones usuales.

Fuentes: Kahan (1987): https://homes.cs.washington.edu/~ztatlock/599z-17sp/papers/branch-cuts-kahan-87.pdf · Wikipedia, "Extended real number line": https://en.wikipedia.org/wiki/Extended_real_number_line · Wikipedia, "Riemann sphere": https://en.wikipedia.org/wiki/Riemann_sphere · Wikipedia, "Signed zero": https://en.wikipedia.org/wiki/Signed_zero

## Correspondencias con el sistema lógico

| Matemático | Lógico | Correspondencia |
| --- | --- | --- |
| Álgebra de 0 y 1 | Conectivas (Boole, 1847) | La lógica se escribe como álgebra: y es multiplicar, no es 1 − x |
| Multiplicar por cero | Explosión | Las dos borran toda distinción |
| Identidad, ecuación, desigualdad | ∀, ∃, ∀x ∈ T | Para qué formas vale una isología (Q12) |
| ε-δ | Cuantificadores anidados | El límite necesita "para todo" y "existe" |
| Función y su cálculo | Demostración y su tipo (Curry–Howard) | Transformar y demostrar son el mismo acto |
| Raíz que existe sin radicales (Abel) | Verdad sin demostración (Gödel); existir es construir (Brouwer) | Existir contra poder escribirse (Q13) |
| Núcleo, + C | Abducción | Reformar devuelve candidatos; hace falta información de fuera para elegir |
| Aritmética | Sistemas formales que la contienen | Gödel (1931) muestra que la aritmética no se valida a sí misma |

## Fuentes de axiomas, dualidades y huecos

Wikipedia: "Peano axioms" https://en.wikipedia.org/wiki/Peano_axioms · "Presburger arithmetic" https://en.wikipedia.org/wiki/Presburger_arithmetic · "Field (mathematics)" https://en.wikipedia.org/wiki/Field_(mathematics) · "Indeterminate form" https://en.wikipedia.org/wiki/Indeterminate_form · "Vector space" https://en.wikipedia.org/wiki/Vector_space · "Rank–nullity theorem" https://en.wikipedia.org/wiki/Rank%E2%80%93nullity_theorem · "Zermelo–Fraenkel set theory" https://en.wikipedia.org/wiki/Zermelo%E2%80%93Fraenkel_set_theory · "Cardinal number" https://en.wikipedia.org/wiki/Cardinal_number · "Signed zero" https://en.wikipedia.org/wiki/Signed_zero · "Projectively extended real line" https://en.wikipedia.org/wiki/Projectively_extended_real_line · "Extended real number line" https://en.wikipedia.org/wiki/Extended_real_number_line
