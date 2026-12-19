# MGT: correspondencias con el cálculo

2026-12-15 · Dan · MGT v0.10

Tercera rama del sistema matemático, después de la aritmética (aritmetica.md) y el álgebra (algebra.md). Mismas marcas: **encaja**, **encaja con costo** o **no encaja**, y cada desencaje se anota como hueco, sin forzarlo.

## 1. Los elementos

| Cálculo | MGT | Encaje |
| --- | --- | --- |
| Función | Transformación: de cada forma inicial, una forma final | Encaja |
| Límite (lím f(x) cuando x → a) | La forma final a la que se tiende al llevar la forma inicial al extremo, sin llegar | Encaja con costo. El valor depende del camino, no solo de la forma inicial y la transformación (hueco H7) |
| ε-δ (Cauchy: ε en una demostración del *Cours d'analyse*, 1821, según Freudenthal; ε con δ en una demostración en 1823, según Grabiner; Weierstrass, década de 1860; precisado el 16 dic) | Refinar y confinar: el fin fija cuánto error tolera (ε) y la forma inicial debe acercarse lo necesario (δ) | Encaja con costo: "para todo ε existe δ" necesita cuantificadores, que el MGT no tiene (H5, Q12) |
| Continuidad | La transformación conserva la cercanía: el límite de f es f del límite | Encaja. Una discontinuidad evitable es un hueco de un punto que el camino llena (HF-7) |
| Derivada | Transformar una transformación: de f, su ritmo de cambio | Encaja. Es la v = d/t de Dan llevada al extremo, con d y t tendiendo a cero a la vez. Pierde las constantes (sección 3) |
| Integral | Agregar al extremo: infinitas partes infinitesimales | Encaja. Es la escala del MGT: de lejos una transformación, de cerca infinitas |
| Teorema fundamental del cálculo | Derivar e integrar son transformar y reformar | Encaja, salvo el núcleo (sección 3) |
| Serie (suma infinita) | Cadena infinita de agregaciones | Encaja con costo: qué suma tiene depende del método, y el método lo elige el fin (C3) |
| Serie de Taylor (1715) | Reformar una función desde sus derivadas en un punto | Encaja con costo: es PR-1, y no siempre recupera la función (C5) |
| Ecuación diferencial | Una forma definida por cómo cambia | Encaja (HF-4) |

## 2. El extremo: tender no es llegar

El límite es la primera operación que no se define por la forma final sino por el camino hacia ella. Tres hechos lo muestran:

- **El valor en el punto no cuenta.** lím sen x / x cuando x → 0 es 1, aunque en x = 0 la expresión es 0/0 y no vale nada.
- **0/0 no es un número, es un registro de cómo se llegó.** x/x, 2x/x y x²/x van a 1, 2 y 0. La forma final "0/0" perdió la razón; el camino la conserva. La derivada es exactamente eso: Δd/Δt con los dos tendiendo a cero, y la velocidad sobrevive.
- **El orden decide.** Una serie que converge sin converger en valor absoluto se puede reordenar para que sume cualquier número (Riemann, 1854). Las mismas formas, en otro camino, dan otra forma final.

Esto es IN-02 en forma exacta: lo que se pierde al llegar al extremo se recupera de cómo se perdió. La regla de L'Hôpital (1696) lo hace mecánico: reemplaza las dos formas que se anulan por sus ritmos de cambio, que sí distinguen.

## 3. Derivar e integrar: transformar y reformar

- **Qué se pierde:** derivar manda toda constante a cero. f y f + 5 tienen la misma derivada. Las constantes son el núcleo de la derivada (algebra.md, sección 3).
- **Cómo se recupera:** integrar devuelve una familia, F + C: una forma inicial más todo el núcleo. Es el mismo patrón que Ax = b.
- **Lo que no se recupera solo:** cuál C fue. Hace falta información de fuera, una condición inicial (PR-2). Por eso una ecuación diferencial necesita tantas condiciones como derivadas.

El teorema fundamental (Newton y Leibniz, décadas de 1660–1680, con Barrow antes) dice que integrar deshace derivar salvo exactamente lo perdido, y que derivar deshace integrar sin pérdida. Un par transformar/reformar que conserva en un sentido y pierde en el otro.

## 4. Cero e infinito (Q1)

El cálculo es donde cero e infinito se tocan con más precisión. Lo que dice, sin probar la hipótesis de Dan:

- **Tender a infinito es tender a cero visto al revés.** x → ∞ si y solo si 1/x → 0. En cálculo, "llevar a infinito" e "igualar a cero" son la misma operación leída desde dos lados de la inversión. Esto responde en parte la pregunta de Dan de si tender a infinito podría ser también un camino para reconciliar: en cálculo lo es, y es el mismo camino que el cero.
- **En la esfera de Riemann (década de 1850), 0 e ∞ son dos polos con el mismo rango.** La esfera es el plano completado con un solo punto, ∞: completar con el infinito como operación de rutina (Q3, HF-7). La transformación z → 1/z los intercambia, y otras transformaciones (Möbius) llevan cualquier punto a ∞. Ninguno es especial; lo especial es la carta.
- **Un plano cartesiano no puede contener a los dos.** La esfera necesita dos cartas, una centrada en 0 (z) y otra en ∞ (w = 1/z), unidas por esa isología. Con una sola carta, uno de los dos queda fuera. Es la forma más exacta que encontré de la sospecha de Dan de que la representación cartesiana está sesgada por dualidades.
- **"Entre 0 y 1 también está infinito" tiene forma exacta.** x ↦ x/(1 − x) lleva [0, 1) a [0, ∞) sin perder nada, y una biyección parecida muestra que el intervalo (0, 1) tiene tantos puntos como toda la recta, en el sentido de tamaño de Cantor.
- **Lo que no se reconcilia.** Aun en la esfera, 0 · ∞, ∞ − ∞ y 0/0 siguen sin valor. La inversión reconcilia los extremos, pero no dice qué pasa cuando se combinan. Ahí el cálculo vuelve al camino (sección 2).

Es la forma más cercana a Q1 que dan las matemáticas, no una prueba de ella.

### Cómo trataron el 0 y el ∞ quienes formalizaron el límite

Dan preguntó si quienes crearon los límites abordaron la relación entre 0 e ∞, y pidió confirmar que la habían resuelto "excluyéndolos". Lo investigué y corrijo esa frase: vale para Weierstrass y Gauss, en parte para Cauchy, y no vale para Bolzano, Riemann ni Robinson. Cada uno decidió algo distinto.

| Quién | Qué hizo con 0 e ∞ | ¿Los reconcilia? |
| --- | --- | --- |
| Wallis, 1655–1656 | Introdujo el símbolo ∞ (*De sectionibus conicis*, *Arithmetica infinitorum*) | No: le da nombre |
| Leibniz, 1684–1687 | Infinitesimales como cantidades, y la ley de continuidad: lo que vale para lo finito vale también en el término | Los usa sin definirlos |
| Bolzano, 1817 | Continuidad sin infinitesimales; los diferenciales como "elementos ideales", como los puntos al infinito de la geometría proyectiva | Los trata como ideales |
| Cauchy, 1821 | Un infinitesimal es una variable "que tiene el cero por límite"; el ∞, el límite de una variable que supera todo número. Laugwitz y Katz leen en su obra infinitesimales genuinos; el debate sigue | Los vuelve destinos de un camino, no números |
| Gauss, 1831 | En una carta a Schumacher protesta contra usar el infinito "como algo completo"; solo como límite | Lo evita a propósito |
| Weierstrass, década de 1860 | ε-δ: solo números finitos y desigualdades. El ∞ queda como abreviatura de "crece sin cota" | Los evita: el ∞ no es un número |
| Cantor, 1874–1897 | Infinito actual: cardinales y ordinales transfinitos. Llamó a los infinitesimales "bacilos del cólera de las matemáticas" | Da forma al ∞, pero no a su recíproco |
| Riemann y la recta proyectiva | Un solo punto ∞, con 1/0 = ∞ y 1/∞ = 0 | Sí: la inversión los intercambia. 0/0 y 0 · ∞ quedan sin definir |
| Recta real extendida (+∞ y −∞) | a + ∞ = ∞; ∞ − ∞, 0 · ∞ y ∞/∞ sin definir. En medida y probabilidad se conviene 0 · ∞ = 0 | Por convención, según el fin |
| Robinson, 1961 | Hiperreales: infinitesimales distintos de cero y números infinitos; el recíproco de un infinito es infinitesimal | Sí, de la forma más completa: ε · (1/ε) = 1 |

Lo que muestra:

1. **La relación entre 0 e ∞ sí tiene forma en las matemáticas, y en dos versiones:** la inversión de la esfera de Riemann, entre los puntos 0 e ∞, y la reciprocidad de Robinson, entre cada infinitesimal y su infinito. Weierstrass no la resolvió: la dejó fuera del número, y así se enseña el cálculo desde entonces.
2. **Las formas indeterminadas lo son porque el 0 olvida de qué infinitesimal venía.** En los hiperreales cada infinitesimal conserva quién es: ε/ε = 1 y ε²/ε = ε, y el valor queda determinado. Es el camino (sección 2) guardado dentro de la forma, y otra vez el patrón de que lo perdido tiene forma.
3. **Ninguna de las dos versiones da valor a 0 · ∞ sin saber de dónde viene cada uno.** Donde una sola cifra tiene que bastar, como en la teoría de la medida, decide el fin, por convención.

Fuentes:

- Stanford Encyclopedia of Philosophy, "Continuity and Infinitesimals", sección 5 (Bolzano, Cauchy, Weierstrass, Cantor) y sección 1 (Robinson): https://plato.stanford.edu/entries/continuity/
- MacTutor, "Cauchy's Calculus" (definiciones de límite e infinitesimal): https://mathshistory.st-andrews.ac.uk/Extras/Cauchy_Calculus
- M. Katz, "A two-track tour of Cauchy's Cours" (las dos lecturas de Cauchy): https://arxiv.org/abs/2107.00207
- MacTutor, "Infinity" (Wallis, Aristóteles, la carta de Gauss de 1831): https://mathshistory.st-andrews.ac.uk/HistTopics/Infinity.html
- Wikipedia, "Projectively extended real line" y "Extended real number line" (qué operaciones quedan sin definir y la convención 0 · ∞ = 0)

### La división como cuántas veces cabe

Dan (16 dic) lee la división como cuántas veces cabe b en a, que es la lectura estándar. Corresponde con los valores de la esfera de Riemann:

| División | Cuántas veces cabe | En la esfera de Riemann |
| --- | --- | --- |
| 0/∞, y a/∞ con a finito | ∞ no cabe ninguna vez | 0 |
| ∞/0, y a/0 con a distinto de 0 | Ningún número de veces basta: sumar ceros nunca llega | ∞, sin signo. La recta real lo deja sin valor, porque no sabe si es +∞ o −∞ |
| 0/0 | Cualquier número de veces: q · 0 = 0 para todo q | Sin definir |
| ∞/∞ | Cualquier número de veces: q · ∞ = ∞ para todo q distinto de 0 | Sin definir |

Lo que muestra (inferido): una forma indeterminada es una forma final a la que llegan todas las iniciales, como el núcleo o la constante de integración (PR-10, PR-13). 0/0 admite cualquier número, que es lo que Dan llama el 0 potencial (Q1).

Fuente: J. Nelson, notas "Infinities in the Complex Plane", James Madison University (z/0 = ∞, z/∞ = 0, ∞/0 = ∞, 0/∞ = 0; 0/0 e ∞/∞ sin definir): https://educ.jmu.edu/~nelsonhy/math360_15/pointInfinity.pdf

## 5. Las formas que llenaron huecos

| Hueco | Forma que lo llenó | Qué pagó |
| --- | --- | --- |
| Velocidad en un instante, área bajo una curva | Infinitesimales (Leibniz, 1684) y fluxiones (Newton, 1665–1666). Newton habló de "razones primeras y últimas" (1687), cerca del límite, sin definirlo | Usarlos sin definirlos: Berkeley (1734) llamó "fantasmas de cantidades difuntas" a los incrementos evanescentes de las fluxiones de Newton (precisado el 16 dic) |
| Qué es un infinitesimal | Límite ε-δ (Cauchy, 1821; Weierstrass) | Desapareció el infinitesimal: se ganó rigor y se perdió la intuición |
| Recuperar el infinitesimal | Análisis no estándar (Robinson, 1961) | Una forma que se había perdido y volvió. Su construcción no se puede escribir explícitamente: usa el axioma de elección o una forma débil de él (H6, Q13) |
| Integrar funciones muy discontinuas (Dirichlet, 1829) | Integral de Lebesgue (1902), que parte las salidas en vez de las entradas | Construir la medida. Cambiar qué se parte cambió qué se pierde, como en la aritmética (partición entre forma inicial y transformador) |
| Sumar series divergentes (Grandi, 1703: 1 − 1 + 1 − … ) | Métodos de suma (Cesàro, 1890; Abel; continuación analítica) | La suma deja de ser única: depende del método elegido |

## 6. Lo que muestran

1. **El cálculo hace lo que el MGT llama escala.** De lejos una transformación, de cerca infinitas; la integral las agrega, la derivada mira una.
2. **El camino lleva información que la forma final pierde.** 0/0 no dice nada; cómo se llegó a 0/0 lo dice todo.
3. **El núcleo vuelve, en otra forma.** Derivar pierde las constantes; integrar las devuelve como familia; una condición de fuera elige una.
4. **Cero e infinito se intercambian por inversión.** La dualidad está en la carta, no en la esfera.
5. **Una forma perdida se recuperó.** El infinitesimal se fue en 1821 y volvió en 1961, con otra forma. Es un caso histórico de la hipótesis de Dan (Q9).
6. **El fin decide cuando el extremo no basta.** Qué suma tiene una serie divergente lo decide el método; qué ε basta lo decide el fin.

## 7. Huecos

### Del MGT

- **H7. El camino.** En el MGT la forma final depende de la forma inicial y de la transformación. En un límite depende también del camino: el orden de una serie, la manera en que dos formas tienden a cero. El MGT no tiene dónde poner el camino (Q14).
- **H8. Cadenas infinitas.** El MGT encadena MGT y los anida por escala, pero no dice si una cadena infinita tiene forma final. Zenón (s. V a. C.) lo planteó; el cálculo lo resuelve con el límite, que el MGT no nombra.
- **H5, más evidencia.** ε-δ y la continuidad necesitan "para todo" y "existe" (Q12).
- **H3, más evidencia.** La derivada y la integral transforman transformaciones (Q8).

### Del cálculo (huecos de diseño)

- **C1. Fundamentos.** Casi 140 años de cálculo (1684–1821) sin definir su objeto central.
- **C2. La intuición falla.** Weierstrass (1872) dio una función continua sin derivada en ningún punto; una serie de Fourier de funciones suaves puede dar una discontinua.
- **C3. Las series divergentes no tienen una suma.** El fin elige el método; con otro método, otra suma.
- **C4. 0 · ∞, ∞ − ∞ y 0/0 siguen sin valor**, aun con 0 e ∞ reconciliados por la inversión.
- **C5. Un punto no siempre contiene la forma.** e^(−1/x²) tiene todas sus derivadas en 0 iguales a cero y no es la función cero: su serie de Taylor la pierde entera.

## 8. El flujo: fluentes y fluxiones (Newton)

Agregado el 18 dic, por la hipótesis 42 de Dan (MGT.md): el equivalente de un foco en 1D sería el flujo.

**Definición original, auditada.**
- Newton, *Introductio ad Quadraturam Curvarum* (1704; texto de la edición de Jones, 1711): "Quantitates Mathematicas non ut ex partibus quam minimis constantes, sed ut motu continuo descriptas hic considero." Y: "Lineæ describuntur ac describendo generantur non per appositionem partium sed per motum continuum punctorum". En español: considera las cantidades no como hechas de partes mínimas, sino descritas por un movimiento continuo; las líneas se describen, y al describirse se generan, no juntando partes sino por el movimiento continuo de puntos.
- Newton, *The Method of Fluxions* (escrito en 1671, impreso en 1736), §60: "Now those Quantities which I consider as gradually and indefinitely increasing, I shall hereafter call Fluents, or Flowing Quantities", y a sus velocidades "(which I may call Fluxions, or simply Velocities or Celerities,)". En el §59 las cantidades se piensan "generated after the manner of a Space, which a Body or Thing in Motion describes".
- La frase "Mathematical Quantity, particularly Extension, may be conceived as generated by continued local Motion" es del prefacio del editor, John Colson, no de Newton.

| Newton | MGT | Marca |
| --- | --- | --- |
| La línea, generada por el movimiento continuo de un punto, no por juntar partes | El flujo como lo que corresponde al foco en 1D (hip. 42) | **Encaja con costo** |

- **Por qué encaja:** en Newton la línea no se hace de puntos juntos, sino de un punto que se mueve. Eso corresponde con un foco que fluye, y no con muchos focos en fila.
- **El costo:** Newton define el flujo con el tiempo y la velocidad ("velocities"), y sus fluentes "increasing": un solo sentido. El MGT aún no tiene ni tiempo ni velocidad, y la dirección de 1D tiene dos sentidos. Queda abierto en MGT.md, hip. 42.
- **Lo que Newton no dice:** que el punto que se mueve sea un foco, ni que enfoque algo. Esa parte es de Dan.

Fuentes: [Newton, *Introductio ad Quadraturam Curvarum*, ed. Wilkins](https://www.maths.tcd.ie/pub/HistMath/People/Newton/Quadratura/IntQuad.pdf) · [Newton, *The Method of Fluxions* (1736)](https://dn760107.eu.archive.org/0/items/methodoffluxions00newt/methodoffluxions00newt_hocr.html)

## Siguiente peldaño

Álgebra lineal, como pidió Dan. La derivada es la mejor transformación lineal cerca de un punto, y ahí se unen los dos peldaños.

Fuente del ε de 1821 (corregido el 17 dic): Freudenthal, "Cauchy, Augustin-Louis", *Dictionary of Scientific Biography*, vol. 3, 1981, p. 137, citado en Katz, "A two-track tour of Cauchy's *Cours*" (2021): https://arxiv.org/abs/2107.00207. Grabiner no lo dice. Fuente de la precisión sobre Cauchy (16 dic): Grabiner, "Who Gave You the Epsilon? Cauchy and the Origins of Rigorous Calculus", *American Mathematical Monthly* 90(3), 1983: 185–194: https://scholarship.claremont.edu/pitzer_fac_pub/122 · Grabiner, "The Origins of Cauchy's Theory of the Derivative", *Historia Mathematica* 5, 1978: 379–409: https://abel.math.harvard.edu/~knill/teaching/summer2014/exhibits/lagrange/grabiner.pdf
