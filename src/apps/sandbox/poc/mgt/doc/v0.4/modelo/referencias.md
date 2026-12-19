# Referencias del MGT

Fuentes, autores y sistemas que fueron saliendo en la conversación del canal, en sus hilos y en los archivos del modelo, del 15 al 17 de diciembre de 2026. Sirven para citar y para construir las correspondencias.

## Cómo leer cada entrada

- **Datos:** edición, DOI o dirección, solo cuando aparecen en las fuentes o se comprobaron.
- **Qué dice:** el contenido usado, con cita corta cuando la hay.
- **Dónde surgió:** archivo y sección, o fecha del mensaje (UTC).
- **Para qué en el MGT:** la correspondencia, hipótesis o pregunta a la que sirve.
- **Estado:**
  - *verificado (fuente):* se leyó el original, su ficha editorial o una traducción publicada.
  - *verificado en fuente secundaria (cuál):* los datos vienen de una enciclopedia, bibliografía u obra que lo cita.
  - *no verificado (dónde se buscó):* nadie lo ha cotejado todavía.
  - *solo mencionado:* nombre o sistema sin obra concreta.
- Lo comprobado durante esta auditoría (17 dic) se dice como "comprobado hoy" o "verifiqué". Rutas relativas a `mgt/modelo/` salvo que digan otra cosa. Un autor puede aparecer en más de un campo cuando se usó de dos maneras (por ejemplo, Peirce como lógico y como semiótico).

## Resumen

| Campo | Referencias | Verificadas | No verificadas | Solo mencionadas |
|---|---|---|---|---|
| Matemática | 225 | 191 | 1 | 33 |
| Física | 86 | 51 | 0 | 35 |
| Semiótica | 15 | 14 | 0 | 1 |
| Lógica | 114 | 99 | 0 | 15 |
| Filosofía | 66 | 57 | 0 | 9 |
| **Total** | **506** | **412** | **1** | **93** |

De las verificadas, una parte lo está solo en fuente secundaria, y algunas tienen una parte sin comprobar (sección 7); cada entrada lo dice.

## Contenido

1. Matemática
2. Física
3. Semiótica
4. Lógica
5. Filosofía
6. Correcciones a los archivos del modelo
7. Pendientes de verificar
8. Cómo mantener este archivo

## 1. Matemática

### 1. Cero con signo, IEEE 754 y aritmética de cómputo

#### Kahan, W. (1987). *Branch Cuts for Complex Elementary Functions, or Much Ado About Nothing's Sign Bit*.
- Datos: en A. Iserles y M. J. D. Powell (eds.), *The State of the Art in Numerical Analysis*, 1987, pp. 165–211 (comprobado hoy en la bibliografía de arXiv 1109.2809). Copias: https://homes.cs.washington.edu/~ztatlock/599z-17sp/papers/branch-cuts-kahan-87.pdf · https://people.freebsd.org/~das/kahan86branch.pdf
- Qué dice: con cero con signo las funciones "can all be continuous up to and onto their boundary slits"; el signo del cero es "an auxiliary variable that conveys one bit of information"; "All four zeros ±0 ± i0 are arithmetically equal"; "+0 = −0, so the ambiguity is benign"; √(−1 − i0) = +0 − i; "different representations of infinity are customarily associated with different paths that tend to infinity".
- Dónde surgió: conversación del canal, 2026-12-16 (19:41, "Kahan defendió el cero con signo en 1987"); preguntas.md Q7 y Q21; correspondencias/matematica/sistema.md ("Operaciones en los bordes"); direccion.md §1; hiperesfera-investigacion.md §1–2; consideraciones.md (Fuentes, cubo de dualidades).
- Para qué en el MGT: precedente directo de ±0 como dirección de llegada (dirección de 0 e ∞, Q21, Q22); igualdad en dos niveles (−0 = +0 al comparar, distintos en forma); PR-14 e IN-02 (el signo recupera lo que perdió la forma final "0").
- Estado: verificado (original abierto, leído según direccion.md e hiperesfera-investigacion.md; datos del volumen comprobados hoy).

#### IEEE 754 (1985; revisión 2008). *Standard for Floating-Point Arithmetic*.
- Datos: norma IEEE; cita del texto vía foro de Python: https://bugs.python.org/msg228356 ; Wikipedia "Signed zero": https://en.wikipedia.org/wiki/Signed_zero ; casos especiales de Intel (Nios II): https://www.intel.com/content/www/us/en/docs/programmable/683242/current/special-floating-point-cases.html
- Qué dice: +0 y −0, +∞ y −∞; "−0 and +0 compare as equal"; totalOrder pone −0 antes que +0; la suma de opuestos exactos "shall be +0 in all rounding-direction attributes except roundTowardNegative"; ∞ − ∞ = NaN; 0⁰ = 1; √−0 = −0; atan2(±0, −1) = ±π; "in ordinary arithmetic, the number 0 does not have a sign" (Wikipedia).
- Dónde surgió: conversación del canal, 2026-12-16 (05:07 y siguientes, "−0 no existe en ningún sistema de números; solo como convención en las computadoras"); preguntas.md Q1, Q7, Q19, Q21; sistema.md (tabla de bordes, comprobada corriendo NumPy); direccion.md §1, §4, §6b; consideraciones.md PR-14; los hilos ("IEEE 754 −0 operaciones comprobadas corriendo").
- Para qué en el MGT: dualidades ±0/±∞ (Q7, Q21); parches (0⁰ = 1, (+0) − (+0) = +0, NaN como forma de un hueco); igualdad en dos niveles.
- Estado: verificado en fuente secundaria (texto de la norma citado en bugs.python.org y Wikipedia; operaciones comprobadas ejecutando Python/NumPy según sistema.md). El texto de la norma no se leyó directamente.

#### Goldberg, D. (1991). *What Every Computer Scientist Should Know About Floating-Point Arithmetic*.
- Datos: copia de Oracle: https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html ; la copia dice que reimprime el artículo "published in the March, 1991 issue of Computing Surveys" (comprobado hoy).
- Qué dice: tabla D-3: ∞ − ∞ y 0 · ∞ dan NaN.
- Dónde surgió: hiperesfera-investigacion.md §11 (17 dic).
- Para qué en el MGT: tabla de ∞ − ∞ y 0 · ∞ por sistema.
- Estado: verificado (página leída según §11; año comprobado hoy en la nota de la copia de Oracle).

#### Wolfram Research. *Mathematica: `DirectedInfinity`, `ComplexInfinity`, `Indeterminate`*.
- Datos: https://reference.wolfram.com/language/ref/DirectedInfinity.html · https://reference.wolfram.com/language/tutorial/IndeterminateAndInfiniteResults.html
- Qué dice: DirectedInfinity[z] es "a positive real multiple of the complex number z"; ComplexInfinity = dirección desconocida; con direcciones distintas, "the result depends on the directions", si no es único, Indeterminate. No tiene cero dirigido.
- Dónde surgió: conversación del canal, 2026-12-16 20:42 ("Mathematica le pone ángulo al ∞, pero no al 0"); preguntas.md Q7 y Q22; direccion.md §1, §4, §6b; hiperesfera-investigacion.md §11.
- Para qué en el MGT: ∞ con ángulo (dirección de ∞, Q21–Q22).
- Estado: verificado (documentación oficial leída; la salida de 0 · ∞ no se verificó, era imagen).

#### SymPy. *Infinities and Singularities* (wiki).
- Datos: https://www.github.com/sympy/sympy/wiki/Infinities-and-Singularities
- Qué dice: oo, −oo y zoo (∞ complejo sin ángulo); sin cero con signo.
- Dónde surgió: direccion.md §1 (16 dic).
- Para qué en el MGT: comparación de sistemas con ∞ dirigido.
- Estado: verificado (wiki leída según direccion.md).

#### Hickey, T., Ju, Q. y van Emden, M. H. (2001). *Interval arithmetic: From principles to implementation*.
- Datos: *Journal of the ACM* 48(5), sept. 2001, pp. 1038–1068; DOI 10.1145/502102.502106 (comprobado hoy en Brandeis ScholarWorks: https://scholarworks.brandeis.edu/esploro/outputs/journalArticle/Interval-arithmetic-From-principles-to-implementation/9923958264201921 ). El enlace de los archivos, https://ar5iv.labs.arxiv.org/html/cs/0210015, es otro trabajo, de M. H. van Emden solo: "New Developments in Interval Arithmetic and Their Implications for Floating-Point Standardization" (2002), que se apoya en el de 2001 (comprobado hoy).
- Qué dice: cada operación es la envolvente de todos los resultados posibles {x + y}; usa ±0 para escribir los extremos de los intervalos sin ambigüedad.
- Dónde surgió: direccion.md §6b (cuarta pasada, 16 dic).
- Para qué en el MGT: suma de ceros e infinitos "con principio, no por convención" (Q22).
- Estado: verificado (ficha de J. ACM y arXiv cs/0210015, comprobados hoy). Lo de "Qué dice" viene del enlace de direccion.md, que es el trabajo de van Emden (2002); el de 2001 no se leyó. Atribución corregida en direccion.md el 17 dic (sección 6, n.º 5).

---

### 2. Infinito con dirección, compactaciones y geometría proyectiva

#### Riemann, B. (década de 1850). *Esfera de Riemann* (recta proyectiva compleja).
- Datos: sin obra concreta; Wikipedia "Riemann sphere": https://en.wikipedia.org/wiki/Riemann_sphere ; notas de J. Nelson (JMU), "Infinities in the Complex Plane": https://educ.jmu.edu/~nelsonhy/math360_15/pointInfinity.pdf
- Qué dice: el plano con un solo ∞; z ↦ 1/z intercambia 0 e ∞; z/0 = ∞, z/∞ = 0, 0/0 e ∞/∞ sin definir; necesita dos cartas (z y 1/z).
- Dónde surgió: consideraciones.md (llamada del 15 dic, "Referencias que surgieron en la llamada"); conversación del canal desde 2026-12-15; preguntas.md Q1, Q7, Q21; calculo.md §4; aritmetica.md; sistema.md.
- Para qué en el MGT: dualidad 0/∞ por inversión (Q1, Q7, HF-7); PR-14 (un solo ∞ pierde el signo); "la dualidad está en la carta"; base de la hiperesfera (Q21).
- Estado: verificado en fuente secundaria (Wikipedia; notas de Nelson; las fórmulas de Wikipedia no se pudieron leer, según sistema.md). Atribución a Riemann y fecha: solo mencionado.

#### Recta real extendida y recta proyectiva real.
- Datos: Wikipedia "Extended real number line": https://en.wikipedia.org/wiki/Extended_real_number_line ; "Projectively extended real line": https://en.wikipedia.org/wiki/Projectively_extended_real_line
- Qué dice: dos ∞ (±∞) o uno sin signo; ∞ − ∞, 0 · ∞ sin definir (0 · ∞ = 0 en teoría de la medida).
- Dónde surgió: sistema.md (16 dic); preguntas.md Q7; calculo.md §4.
- Para qué en el MGT: PR-14; tabla de bordes; parches.
- Estado: verificado en fuente secundaria (Wikipedia).

#### Hunter, J. K. *Measure Theory* (notas).
- Datos: https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes.pdf
- Qué dice: en teoría de la medida se fija 0 · ∞ = 0 por convención.
- Dónde surgió: hiperesfera-investigacion.md §11.
- Para qué en el MGT: 0 · ∞ como parche por fin.
- Estado: verificado (notas leídas según §11).

#### Weisstein, E. (MathWorld). *Indeterminate Form*.
- Datos: https://mathworld.wolfram.com/IndeterminateForm.html
- Qué dice: siete formas indeterminadas (0/0, ∞/∞, 0·∞, ∞−∞, 0⁰, 1^∞, ∞⁰).
- Dónde surgió: hiperesfera-investigacion.md §11; preguntas.md Q19 (sexta parte); sistema.md (Wikipedia "Indeterminate form").
- Para qué en el MGT: hipótesis de Dan de que ahí "se asoma" el fondo; PR-13.
- Estado: verificado en fuente secundaria (MathWorld, Wikipedia).

#### Stolfi, J. (1991). *Oriented Projective Geometry: A Framework for Geometric Computations*.
- Datos: Academic Press, ISBN 978-0-12-672025-9 (comprobado hoy en Elsevier y catálogo TAMU); borrador "TwoSidedPlane.tex" (1984): https://xeroxparcarchive.computerhistory.org/cyan/preislcedar/stolfi/th/.TwoSidedPlane.tex!1.html ; Wikipedia "Oriented projective geometry".
- Qué dice: la recta tiene "two additional points at infinity, (1,0) and (-1,0)"; cada punto tiene copia "de arriba" y "de abajo", [x,y,w] ≠ [−x,−y,−w].
- Dónde surgió: conversación del canal, 2026-12-16 19:34 ("Hopf y Stolfi (1991) separan +0 de −0, pero duplican todos los números"); preguntas.md Q21; direccion.md §1.
- Para qué en el MGT: ±∞ distintos en un círculo; separar ±0 (Q21).
- Estado: verificado (ficha editorial comprobada hoy; contenido por Wikipedia y el borrador de 1984).

#### Kottke, C. (2017). *Functorial compactification of linear spaces*.
- Datos: arXiv:1712.03902 (math.DG; comprobado hoy).
- Qué dice: la compactificación radial añade "a sphere of dimension dim(X)−1 at infinity", con 1/r como función de borde (siguiendo a Melrose).
- Dónde surgió: direccion.md §3 (segunda pasada, 16 dic).
- Para qué en el MGT: línea entre −∞ y +∞ con opuestos en los polos y foco al centro (Q22); "fin como borde".
- Estado: verificado (arXiv).

#### Melrose, R. B. — cálculo de scattering y compactificación radial.
- Datos: sin obra concreta en los archivos; citado vía Kottke y Hassell–Melrose–Vasy.
- Qué dice: la esfera al infinito como borde; órdenes medidos con potencias de la función de borde.
- Dónde surgió: direccion.md §3, §7, §8 (H15).
- Para qué en el MGT: tamaño del infinito como exponente sobre un solo fin.
- Estado: solo mencionado.

#### Hassell, A., Melrose, R. B. y Vasy, A. (2001). *Spectral and scattering theory for symbolic potentials of order zero*.
- Datos: arXiv:math/0112163 (comprobado hoy); copia: https://math.mit.edu/~rbm/papers/HMV1proc.pdf
- Qué dice: un símbolo de orden m es ρ^m por algo suave en la compactificación radial.
- Dónde surgió: direccion.md §3.
- Para qué en el MGT: H15 (tamaños de infinito con borde).
- Estado: verificado (arXiv; la revista de publicación no la comprobé).

#### Hardy, G. H. (1910). *Orders of Infinity: The 'Infinitärcalcül' of Paul du Bois-Reymond*.
- Datos: https://archive.org/details/ordersofinfinity00harduoft (serie Cambridge Tracts, no comprobada).
- Qué dice: f crece más que φ cuando f/φ → ∞, sobre la escala logarítmico-exponencial de du Bois-Reymond.
- Dónde surgió: direccion.md §3, §7.
- Para qué en el MGT: H15; tamaños de infinito.
- Estado: verificado (ficha de archive.org comprobada hoy: título, 1910, Cambridge University Press; serie Cambridge Tracts no verificada).

#### du Bois-Reymond, P. — *Infinitärcalcül*.
- Datos: ninguna obra en los archivos.
- Qué dice: escala de órdenes de crecimiento.
- Dónde surgió: direccion.md §3 (vía Hardy).
- Para qué en el MGT: H15.
- Estado: solo mencionado.

#### Strobel, M. (2018). *First Steps in Non-standard Projective Geometry*.
- Datos: arXiv:1804.01850 (math.AG; comprobado hoy).
- Qué dice: espacio proyectivo sobre hiperreales e hipercomplejos, *ℂℙ^d; con d = 1, esfera de Riemann no estándar; la sombra estándar manda los infinitos al ∞ usual.
- Dónde surgió: conversación del canal, 2026-12-16 ~20:45 ("una esfera de Riemann no estándar donde todos los infinitos se juntan"); direccion.md §3.
- Para qué en el MGT: colapso de la línea a un solo ∞ que propuso Dan; Q22.
- Estado: verificado (arXiv).

#### Hitchman, M. P. *Geometry with an Introduction to Cosmic Topology*, §6.1.
- Datos: https://math.libretexts.org/Bookshelves/Geometry/Geometry_with_an_Introduction_to_Cosmic_Topology_(Hitchman)/06%3A_Elliptic_Geometry/6.01%3A_Antipodal_Points
- Qué dice: la antípoda de la esfera de Riemann es z ↦ −1/z̄; 0 e ∞ son antípodas.
- Dónde surgió: direccion.md §5 (16 dic); preguntas.md Q7 (cálculo propio de −1/z̄).
- Para qué en el MGT: una sola transformación cruza las tres dualidades.
- Estado: verificado (libro abierto leído según direccion.md).

#### Lombardo, S. y Mikhailov, A. V. (2004). *Reduction groups and automorphic Lie algebras*.
- Datos: arXiv:math-ph/0407048 (título comprobado hoy; publicado después en Commun. Math. Phys., no comprobado).
- Qué dice: los seis puntos 0, ∞, ±1, ±i de la esfera de Riemann son vértices de un octaedro, permutados por el grupo octaédrico de Möbius, de orden 24.
- Dónde surgió: preguntas.md Q7 (cubo de dualidades, 16 dic); consideraciones.md (Fuentes, cubo de dualidades); conversación del canal, 2026-12-16 01:47.
- Para qué en el MGT: el cubo de Dan está dentro de la esfera (Q7).
- Estado: verificado (arXiv, comprobado hoy).

#### Shulman, M. (2012). *The Shape of Infinity*.
- Datos: arXiv:1209.2735 (comprobado hoy).
- Qué dice: el "círculo al infinito" (∞ con dirección).
- Dónde surgió: preguntas.md Q7; consideraciones.md (cubo de dualidades).
- Para qué en el MGT: esquinas con signo del cubo (±∞, i∞).
- Estado: verificado (arXiv).

#### Kepler (1604) y Desargues (1639) — punto al infinito.
- Datos: ninguna obra citada.
- Qué dice: formalizaron el punto al infinito de la geometría proyectiva.
- Dónde surgió: consideraciones.md, tabla "Qué se formalizó" (16 dic), con "No verifiqué que Cusa influyera en Kepler o Desargues"; conversación del canal, 2026-12-15 (paralelas que se cortan en el infinito).
- Para qué en el MGT: completar con el infinito (Q3, HF-7).
- Estado: solo mencionado (no verificado).

#### Álgebra geométrica conforme.
- Datos: Wikipedia "Conformal geometric algebra": https://en.wikipedia.org/wiki/Conformal_geometric_algebra
- Qué dice: origen y punto al infinito como vectores nulos n₀ y n∞, con n₀ · n∞ = −1.
- Dónde surgió: direccion.md §5.
- Para qué en el MGT: 0/∞ como par que se determina mutuamente.
- Estado: verificado en fuente secundaria (Wikipedia; el producto −1 es derivado por el autor del archivo).

#### Möbius, transformaciones de (grupo de Möbius).
- Datos: sin obra.
- Qué dice: llevan cualquier punto a ∞; actúan en RP³ girando la dirección por arg g′(z).
- Dónde surgió: calculo.md §4; preguntas.md Q7, Q21.
- Para qué en el MGT: operar en la esfera con dirección (Q21).
- Estado: solo mencionado.

---

### 3. Blow-ups, fibrados de direcciones y RP³

#### Popescu-Pampu, P. (2025). *An introduction to real oriented blowups in toric, toroidal and logarithmic geometries*.
- Datos: arXiv:2507.11982 (comprobado hoy).
- Qué dice: reemplaza el origen por "a circle whose points represent the oriented real lines" (polares ℝ≥0 × S¹ → ℂ); la proyección "is a morphism of multiplicative monoids"; (0, u)·(s, v) = (0, uv).
- Dónde surgió: preguntas.md Q21 (16 dic); direccion.md §2, §6, §7.
- Para qué en el MGT: 0 exacto con ángulo que se multiplica (H16, Q21–Q22); "abrir un punto en sus direcciones".
- Estado: verificado (arXiv).

#### Blow-up (explosión de un punto).
- Datos: Wikipedia "Blowing up": https://en.wikipedia.org/wiki/Blowing_up
- Qué dice: cambia un punto por el espacio de direcciones; el usual identifica direcciones opuestas.
- Dónde surgió: preguntas.md Q7 (16 dic); conversación del canal, 2026-12-16 17:35–18:37 (artefacto "Esfera de Riemann y blow-up").
- Para qué en el MGT: conservar ±0 y ±∞ (Q7).
- Estado: verificado en fuente secundaria (Wikipedia; la versión orientada no estaba en esa página, según Q7).

#### Andreatta, M. (2016). *Lifting weighted blow-ups*.
- Datos: arXiv:1609.00156 (comprobado hoy).
- Qué dice: pesos distintos por coordenada.
- Dónde surgió: direccion.md §3.
- Para qué en el MGT: descartado: da escalas a direcciones, no tamaños al infinito.
- Estado: verificado (arXiv).

#### Sunscorch / Stony Brook. *Bundle Examples* (notas).
- Datos: https://www.math.stonybrook.edu/~sunscorch/examples/Bundle_Examples.pdf
- Qué dice: el fibrado de esferas de S² "is diffeomorphic to RP³ which is of course, diffeomorphic to SO(3)".
- Dónde surgió: direccion.md §2.
- Para qué en el MGT: esfera + dirección = T¹S² ≅ RP³ ≅ SO(3), con S³ como cubierta doble.
- Estado: verificado (notas leídas según direccion.md).

#### Schleimer, S. (2023). Ejercicios MA9M7, hoja 3 (3.7 y 3.14).
- Datos: https://sschleimer.warwick.ac.uk/Teach/2023_MA9M7/examples03.pdf
- Qué dice: el haz tangente unitario de S² es homeomorfo a SO(3) y RP³.
- Dónde surgió: preguntas.md Q21 (dirección, segunda parte).
- Para qué en el MGT: forma geométrica de "número + dirección".
- Estado: verificado (según Q21, "verificado").

#### Konno, T. (2002), citando a Klingenberg y Sasaki.
- Datos: https://webhomes.maths.ed.ac.uk/~v1ranick/papers/konno.pdf (título no dado en los archivos).
- Qué dice: el haz tangente unitario de S² es isométrico a RP³.
- Dónde surgió: preguntas.md Q21.
- Para qué en el MGT: ídem.
- Estado: verificado (según Q21; título no verificado). Klingenberg y Sasaki: solo mencionado.

#### Reed, N. *Why quaternions double-cover* (blog).
- Datos: https://reedbeta.com/blog/why-quaternions-double-cover
- Qué dice: giro de ángulo θ = cos θ/2 + sen θ/2 · eje; q y −q dan el mismo giro.
- Dónde surgió: direccion.md §2.
- Para qué en el MGT: +0 y −0 a un cuarto de vuelta en S³.
- Estado: verificado en fuente secundaria (blog de divulgación).

---

### 4. Hiperreales, surreales y números no arquimedianos

#### Robinson, A. (1961). Análisis no estándar (hiperreales).
- Datos: sin obra concreta en los archivos (el libro *Non-standard Analysis* es de 1966; el resultado de 1961 no se cita por título). SEP "Continuity and Infinitesimals", §1: https://plato.stanford.edu/entries/continuity/ ; Wikipedia "Hyperreal number".
- Qué dice: infinitesimales no nulos y números infinitos; el recíproco de un infinito es infinitesimal; ε · (1/ε) = 1; la construcción usa el axioma de elección o una forma débil.
- Dónde surgió: conversación del canal, 2026-12-15 (mensaje 1621/1684: "cada infinito es el recíproco de un infinitesimal"); calculo.md §4–5; consideraciones.md (casos históricos, PR-13); preguntas.md Q21.
- Para qué en el MGT: forma perdida y recuperada (Q9); guardar el camino (PR-13, IN-04); 0 · ∞ indeterminado porque el 0 "olvida" de qué infinitesimal venía.
- Estado: verificado en fuente secundaria (SEP, Wikipedia).

#### Keisler, H. J. *Elementary Calculus: An Infinitesimal Approach*, §1.5.
- Datos: https://math.libretexts.org/Workbench/Elementary_Calculus:_An_Infinitesimal_Approach_(Keisler)/01:_Real_and_Hyperreal_Numbers/1.5:_Infinitesimal,_Finite,_and_Infinite_Numbers
- Qué dice: tabla 1.5.1: H + (−H) = 0, (H + 1) + (−H) = 1; compara H con H².
- Dónde surgió: direccion.md §3–4 (16 dic).
- Para qué en el MGT: regla de las flechas = suma de campo ordenado (Q22).
- Estado: verificado (texto abierto leído).

#### Conway, J. H. — números surreales.
- Datos: vía SEP "Infinity", suplemento de surreales: https://plato.stanford.edu/entries/infinity/surreal-numbers.html (no se cita *On Numbers and Games*).
- Qué dice: ω, ω+1, ω/2, √ω, ω²; ω + (−ω) = 0; ±ε, ±ω.
- Dónde surgió: direccion.md §3–4; preguntas.md Q7.
- Para qué en el MGT: infinitos de distintos tamaños; esquinas del cubo.
- Estado: verificado en fuente secundaria (SEP).

#### Levi-Civita, campo de.
- Datos: Wikipedia "Levi-Civita field": https://en.wikipedia.org/wiki/Levi-Civita_field
- Qué dice: d infinitesimal fijo, d⁻¹ infinito.
- Dónde surgió: direccion.md §3.
- Para qué en el MGT: tamaños de infinito.
- Estado: verificado en fuente secundaria (Wikipedia). Levi-Civita como autor: solo mencionado.

#### Shamseddine, K. y Berz, M. (2005). *Analytical properties of power series on Levi-Civita fields*.
- Datos: Annales mathématiques Blaise Pascal 12(2), 2005, p. 309 en adelante; DOI 10.5802/ambp.209 (comprobado hoy en Numdam).
- Qué dice: su resumen no dice si trata el caso complejo.
- Dónde surgió: direccion.md §3 ("no los leí a fondo").
- Para qué en el MGT: posible fuente para ceros con ángulo complejo.
- Estado: verificado (ficha comprobada hoy; el archivo solo leyó el resumen).

#### Hahn, series de.
- Datos: sin obra; vía Maxwell y Smith (2023).
- Qué dice: t infinitesimal, t⁻¹ infinito; la valuación con fase respeta la suma.
- Dónde surgió: direccion.md §6b.
- Para qué en el MGT: base de ℙ ⋉ Γ (Q22).
- Estado: solo mencionado.

#### Isabelle/HOL (2013). Teoría `NSComplex` (complejos no estándar *ℂ).
- Datos: https://isabelle.in.tum.de/website-Isabelle2013-1/dist/library/HOL/HOL-NSA/NSComplex.html
- Qué dice: "hcomplex = complex star"; `hcmod`, `harg`, `hrcis r a`; `NSDeMoivre`.
- Dónde surgió: direccion.md §3 (segunda pasada, 16 dic).
- Para qué en el MGT: ceros e infinitos con tamaño y ángulo alrededor del foco (*ℂ en forma polar); parte estándar como deformar hacia el foco (lectura propuesta).
- Estado: verificado (biblioteca formal leída).

#### Wikipedia. *Surreal number*.
- Datos: https://en.wikipedia.org/wiki/Surreal_number . Atribuye los números a John H. Conway y el nombre a Donald Knuth (libro de 1974). Complementa la entrada de Conway, que solo usa la SEP.
- Qué dice: "the surreal number system is a totally ordered proper class … containing not only the real numbers but also infinite and infinitesimal numbers."
- Dónde surgió: hiperesfera-investigacion.md, §27, tabla (Dan, punto 15).
- Para qué en el MGT: familia de magnitudes con infinitesimales; la parte estándar redondea y pierde ε.
- Estado: verificado en fuente secundaria (Wikipedia).

---

### 5. Hipercuerpos y sumas que devuelven conjuntos

#### Krasner, M. — hipercuerpo de signos.
- Datos: sin obra en los archivos.
- Qué dice: {0, +1, −1}; 1 + (−1) = {−1, 0, 1}.
- Dónde surgió: direccion.md §6b; conversación del canal, 2026-12-16 ~22:00 ("Solo signos (Krasner, Viro)").
- Para qué en el MGT: suma inducida al olvidar el tamaño (Q22).
- Estado: solo mencionado.

#### Viro, O. (2010). *Hyperfields for Tropical Geometry I. Hyperfields and dequantization*.
- Datos: arXiv:1006.3034 (comprobado hoy). Los archivos citan su charla: https://www.math.stonybrook.edu/~oleg/math/talks/HGtalk.pdf
- Qué dice: hipercuerpo de fases S¹ ∪ {0}; x + (−x) = {0, x, −x}; si no son opuestas, el arco corto.
- Dónde surgió: direccion.md §6b; preguntas.md Q22; hiperesfera-investigacion.md §1, §11.
- Para qué en el MGT: suma de 0 e ∞ con dirección por principio (Q22, H16); "desenfoque" según MGT.md (Dos maneras de anular opuestos).
- Estado: verificado (charla leída según direccion.md; artículo arXiv comprobado hoy, no citado en los archivos).

#### Baker, M. y Bowler, N. (2016). *Matroids over hyperfields*.
- Datos: arXiv:1601.01204 (comprobado hoy; publicado en Advances in Math. 2019, no comprobado).
- Qué dice: hipercuerpo de fases y de signos.
- Dónde surgió: direccion.md §6b; hiperesfera-investigacion.md §1, §11.
- Para qué en el MGT: ídem (Q22).
- Estado: verificado (arXiv).

#### Maxwell, J. y Smith, B. (2023). *Geometry of tropical extensions of hyperfields*.
- Datos: arXiv:2309.17302 (v2, 2024); DOI 10.1017/prm.2024.123 (comprobado hoy).
- Qué dice: ℙ ⋉ Γ, pares (fase, tamaño); gana el mayor tamaño; opuestos iguales dan "todo lo más pequeño", con el 0.
- Dónde surgió: conversación del canal, 2026-12-16 ~22:00 ("es tu regla de las flechas"); direccion.md §6b ("la más cercana a lo nuestro"); preguntas.md Q22; hiperesfera-investigacion.md §1.
- Para qué en el MGT: Q22 con fuente; la cancelación deja un conjunto porque se olvidó el tamaño.
- Estado: verificado (arXiv y DOI).

#### Akian, M., Gaubert, S. y Guterman, A. (2013). *Tropical Cramer Determinants Revisited* (max-plus simetrizado).
- Datos: arXiv:1309.6298; DOI 10.1090/conm/616 (Contemporary Mathematics, AMS) (comprobado hoy). Los archivos lo llaman "Max-plus simetrizado (Plus; Akian, Gaubert, Guterman)".
- Qué dice: a ⊖ a no es cero sino un elemento "equilibrado" a°.
- Dónde surgió: direccion.md §6b.
- Para qué en el MGT: guardar que el máximo se alcanza dos veces (Q22).
- Estado: verificado (arXiv). "Plus" (colectivo Max Plus): solo mencionado.

#### Wikipedia. *Tropical semiring*.
- Datos: https://en.wikipedia.org/wiki/Tropical_semiring
- Qué dice: las dos versiones tropicales (máx-suma, mín-suma) son límites del semianillo logarítmico (log semiring), también llamado tropicalización o descuantización, cuando la base va a infinito o a cero. La frase completa no se pudo citar; esto es paráfrasis. Cita a Litvinov 2005 en la bibliografía.
- Dónde surgió: hiperesfera-investigacion.md, §27, "El puente −log" (Dan, punto 15).
- Para qué en el MGT: el puente −log llevado al límite: la suma de probabilidades se vuelve mínimo de costos.
- Estado: verificado en fuente secundaria (Wikipedia; paráfrasis).

#### Litvinov, G. L. (2005). "The Maslov dequantization, idempotent and tropical mathematics: A brief introduction".
- Datos: arXiv:math/0507014, enviado el 1 jul 2005: https://arxiv.org/abs/math/0507014 . La página no da revista ni DOI.
- Qué dice: "Tropical mathematics can be treated as a result of the so-called Maslov dequantization of the traditional mathematics" (fragmento).
- Dónde surgió: hiperesfera-investigacion.md, §27, "El puente −log" (Dan, punto 15).
- Para qué en el MGT: nombre del puente: la "descuantización de Maslov" lleva la aritmética usual a la tropical.
- Estado: verificado (resumen de arXiv leído). Revista no confirmada.

---

### 6. Ruedas, transreales y números duales

#### Carlström, J. (2004). *Wheels – On Division by Zero*.
- Datos: Mathematical Structures in Computer Science 14(1), 143–184; DOI 10.1017/S0960129503004110 (comprobado hoy en Wikipedia "Wheel theory"). Los archivos citan https://en.wikipedia.org/wiki/Wheel_theory
- Qué dice: añade ⊥ a la recta proyectiva para 0/0; sin signo ni dirección.
- Dónde surgió: direccion.md §1, §6b; preguntas.md Q21; hiperesfera-investigacion.md §1.
- Para qué en el MGT: "indeterminado" como resultado (Q21, salida 3).
- Estado: verificado en fuente secundaria (Wikipedia; artículo no leído).

#### Anderson, J. A. D. W. (1997). Números transreales (nulidad Φ).
- Datos: primera mención en "Representing Geometrical Knowledge", Phil. Trans. R. Soc. Lond. B 352(1358), 1997 (según Wikipedia, comprobado hoy); los archivos citan https://en.wikipedia.org/wiki/Transreal_number
- Qué dice: Φ = 0/0 fuera de la recta; ∞ − ∞ = Φ; "not accepted as useful by the mathematics community"; variante del NaN de IEEE.
- Dónde surgió: direccion.md §4, §6b; hiperesfera-investigacion.md §1.
- Para qué en el MGT: comparación de sumas de opuestos (Q22).
- Estado: verificado en fuente secundaria (Wikipedia).

#### Clifford, W. K. (1873). Números duales.
- Datos: obra no citada; Wikipedia "Dual number": https://en.wikipedia.org/wiki/Dual_number
- Qué dice: a + bε con ε² = 0; los de parte real 0 no tienen inverso.
- Dónde surgió: conversación del canal, 2026-12-16 19:41 ("los números duales de Clifford (1873) escriben 5 + ε"); preguntas.md Q21.
- Para qué en el MGT: precedente de "número + dirección"; descartado porque ε² = 0 borra el signo de (+0)·(−0).
- Estado: verificado en fuente secundaria (Wikipedia).

#### Grünwald, J. (1906) y Segre, C. (1912). Recta proyectiva de los números duales.
- Datos: obras no citadas; vía Wikipedia "Dual number".
- Qué dice: agrega una recta entera de infinitos [1 : yε]; es un cilindro.
- Dónde surgió: conversación del canal, 2026-12-16 19:46; preguntas.md Q21.
- Para qué en el MGT: ídem.
- Estado: verificado en fuente secundaria (Wikipedia).

#### Laguerre, E. — transformaciones de Laguerre.
- Datos: Wikipedia "Laguerre transformations": https://en.wikipedia.org/wiki/Laguerre_transformations
- Qué dice: actúan sobre rectas orientadas, no sobre puntos.
- Dónde surgió: preguntas.md Q21.
- Para qué en el MGT: ídem.
- Estado: verificado en fuente secundaria (Wikipedia).

---

### 7. Hopf, cuaterniones y rotaciones en 4D

#### Hopf, H. (1931). *Über die Abbildungen der dreidimensionalen Sphäre auf die Kugelfläche*.
- Datos: Mathematische Annalen 104, 637–665 (EuDML, comprobado hoy: https://eudml.org/doc/159489). Escaneo: https://webhomes.maths.ed.ac.uk/~v1ranick/papers/hopf.pdf
- Qué dice: fibración S¹ → S³ → S²; cada punto de la esfera de Riemann es un círculo de la hiperesfera; lo que Riemann no ve es la fase común e^{iφ}; invariante de Hopf 1.
- Dónde surgió: conversación del canal, 2026-12-16 19:04 ("Hopf, 1931"), 19:23 (Dan: "O sea lo que estoy buscando es lo que hizo Hopf?"); MGT.md (Hiperesfera y esfera de Riemann, 16 dic 9:42 PM); preguntas.md Q21; hiperesfera-investigacion.md §3 y §12; historial.md.
- Para qué en el MGT: Q21 (hiperesfera de las cuatro dualidades); la "dirección" que Riemann no ve; pérdida de información de 4D a 3D (S³ → S² pierde un ángulo); conjetura de paridad del invariante.
- Estado: verificado (datos en EuDML, según §12 y comprobado hoy). Sin cita textual: Springer pide sesión y el escaneo no tiene texto (§12).

#### Hopf, H. (1935). Fibración S⁷ → S⁴ (fibras S³).
- Datos: obra no citada.
- Qué dice: versión con cuaterniones.
- Dónde surgió: conversación del canal, 2026-12-16 19:09 ("Existe otra versión con esferas… (Hopf, 1935)").
- Para qué en el MGT: alternativa cuaterniónica para Q21.
- Estado: solo mencionado (no verificado).

#### Hopf, invariante de.
- Datos: Wikipedia "Hopf invariant"; Wikipedia "Hopf fibration": https://en.wikipedia.org/wiki/Hopf_map
- Qué dice: entero asociado a mapas S³ → S².
- Dónde surgió: preguntas.md Q21 (cálculos propios: g(u,v) con invariante 2; conjetura de paridad); inventario.md.
- Para qué en el MGT: conjetura "f(−p) = −f(p) ⇒ invariante par" (sin prueba revisada).
- Estado: verificado en fuente secundaria (Wikipedia). La conjetura es cálculo propio, sin fuente.

#### Lyons, D. W. (2003). *An Elementary Introduction to the Hopf Fibration*.
- Datos: Mathematics Magazine 76(2), 87–98 (comprobado hoy en arXiv:2212.01642).
- Qué dice: introducción elemental a S¹ → S³ → S².
- Dónde surgió: hiperesfera-investigacion.md §3 (17 dic).
- Para qué en el MGT: fuente de que Riemann no ve la fase.
- Estado: verificado (datos de revista comprobados hoy).

#### Urbantke, H. K. (2003). *The Hopf fibration – seven times in physics*.
- Datos: copia https://users.fuw.edu.pl/~suszek/pdf/Urbantke2003.pdf (título y revista, J. Geom. Phys., no comprobados).
- Qué dice: apariciones de Hopf en física y matemática.
- Dónde surgió: hiperesfera-investigacion.md §3.
- Para qué en el MGT: ídem.
- Estado: verificado (PDF leído según §3; título no verificado).

#### Hamilton, W. R. (1843). Cuaterniones (carta a Graves) y *On Quaternions* (1844, impreso 1847).
- Datos: carta del 17 oct. 1843: https://www.maths.tcd.ie/pub/HistMath/People/Hamilton/QLetter/QLetter.html ; *Proc. Royal Irish Academy* 3 (1847), leído 11 nov. 1844: https://www.maths.tcd.ie/pub/HistMath/People/Hamilton/Quatern2/Quatern2.html
- Qué dice: i² = j² = k² = ijk = −1, de ahí ij = k y ji = −k; la parte escalar del producto de dos vectores es menos el producto punto.
- Dónde surgió: conversación del canal, 2026-12-16 18:46 ("los cuaterniones de Hamilton viven en 4D con ±1, ±i, ±j, ±k"); 2026-12-17 (Dan: "me huele a quaternion"); algebra.md §5; producto-punto.md; hiperesfera-investigacion.md §4; MGT.md (Raíces del sentido).
- Para qué en el MGT: cuatro dualidades como ejes iguales del 16-cell (Q21); conmutación con signo ij = −ji como isología; "cada forma nueva paga con otra distinción" (pierden la conmutatividad).
- Estado: verificado (textos de TCD leídos según producto-punto.md).

#### Hamilton, W. R. (1833/1835, impreso 1837). *Theory of Conjugate Functions, or Algebraic Couples*.
- Datos: https://www.maths.tcd.ie/pub/HistMath/People/Hamilton/Couples.html ; MacTutor "Hamilton".
- Qué dice: un complejo es un par de reales; i = (0, 1); (a,b)(c,d) = (ac − bd, ad + bc).
- Dónde surgió: conjuntos.md (dualidades real/imaginario, 16 dic).
- Para qué en el MGT: la dualidad real/imaginario en su definición original; el giro por i es consecuencia, no definición.
- Estado: verificado (texto de TCD).

#### Graves, J. T. y Cayley, A. (1843–1845). Octoniones.
- Datos: sin obra.
- Qué dice: pierden también la asociatividad.
- Dónde surgió: algebra.md §5.
- Para qué en el MGT: escalera de números que se acaba (B4).
- Estado: solo mencionado.

#### Hurwitz, A. (1898). *Ueber die Composition der quadratischen Formen von beliebig vielen Variablen*.
- Datos: Nachr. Ges. Wiss. Göttingen 1898; ficha EuDML https://eudml.org/doc/58420 (comprobada hoy; páginas no comprobadas). Los archivos no dan obra.
- Qué dice: con esas reglas solo hay cuatro álgebras de división normadas: dimensiones 1, 2, 4 y 8.
- Dónde surgió: algebra.md §6–7 (B4); sistema.md; resumen.md.
- Para qué en el MGT: "a veces la escalera se acaba".
- Estado: verificado (ficha EuDML comprobada hoy; en los archivos solo mencionado).

#### Baez, J. (2021). *The Binary Octahedral Group* (n-Category Café, 25 dic. 2021).
- Datos: https://golem.ph.utexas.edu/category/2021/12/the_binary_octahedral_group.html (comprobado hoy).
- Qué dice: los seis polos "are the corners of an octahedron"; "0, ±1, ±i, ∞ on the Riemann sphere"; ±1, ±i, ±j, ±k son los vértices del "cross-polytope" (16-cell).
- Dónde surgió: preguntas.md Q7 y Q21; direccion.md §5; consideraciones.md (cubo de dualidades).
- Para qué en el MGT: tres dualidades iguales en Riemann; cuatro en S³ (Q7, Q21).
- Estado: verificado (leído según Q21 y comprobado hoy).

#### Mathews, D. V. (2023). *Spinors and horospheres*.
- Datos: Daniel V. Mathews, arXiv:2308.09233 (math.GT), v1 18 ago 2023, v2 3 mar 2025: https://arxiv.org/abs/2308.09233v2
- Qué dice: correspondencia biyectiva entre espinores no nulos y horoesferas con decoración de espín en ℍ³ (Teorema 1). La aplicación a banderas, Φ₁, es 2 a 1: "Φ₁ is smooth, surjective and 2–1", así que κ y −κ dan la misma bandera. La frase "φ₁(κ) = φ₁(κ′) iff κ = e^{iθ}κ′" es de otra aplicación, φ₁(κ) = κκ* (a las matrices hermíticas, con imagen en el cono de luz), cuyas fibras son círculos de fase. En el recubrimiento doble, "rotating the flag through 2π is no longer a loop, but rotating the flag through 4π gives a loop". La frase "κ y −κ dan la misma bandera y difieren en un giro de 2π" es nuestra lectura, no una cita.
- Dónde surgió: preguntas.md, Q21.
- Para qué en el MGT: en Hopf, el signo que separa es el del espinor, no el de 0/∞.
- Estado: verificado (arXiv, ficha y texto, 17 dic). La frase del proyecto es paráfrasis.

#### Penrose, R. y Rindler, W. (1984). *Spinors and Space-Time*.
- Datos: obra no detallada en los archivos. Vol. 1, *Two-spinor calculus and relativistic fields*, Cambridge University Press, 1984 (comprobado hoy en el catálogo de la MPDL: https://ebooks.mpdl.mpg.de/ebooks/Record/EB001383152 ).
- Qué dice: espinores y su signo.
- Dónde surgió: preguntas.md Q21; direccion.md §5 ("busqué en Baez, Hopf, Penrose y Rindler").
- Para qué en el MGT: búsqueda de la cuarta dualidad.
- Estado: solo mencionado.

#### Rotaciones en 4D (rotación isoclínica).
- Datos: Wikipedia "Rotations in 4-dimensional Euclidean space": https://en.wikipedia.org/wiki/Rotations_in_4-dimensional_Euclidean_space
- Qué dice: multiplicar por un cuaternión gira ℝ⁴ en dos planos; qpq⁻¹ combina izquierda y derecha.
- Dónde surgió: hiperesfera-investigacion.md §3.
- Para qué en el MGT: por qué la vuelta en 4D es distinta (360° frente a 720°; pérdida de 1 bit en S³ → SO(3)).
- Estado: verificado en fuente secundaria (Wikipedia).

#### Álgebras de Clifford (cuaterniones = Cl₀,₂).
- Datos: Wikipedia "Clifford algebra": https://en.wikipedia.org/wiki/Clifford_algebra
- Qué dice: los cuaterniones son Cl₀,₂; superálgebras con signo al intercambiar.
- Dónde surgió: hiperesfera-investigacion.md §8.
- Para qué en el MGT: ij = −ji como intercambio con signo simétrico.
- Estado: verificado en fuente secundaria (Wikipedia).

#### 16-cell (politopo cruzado de 4D) y teseracto.
- Datos: sin obra.
- Qué dice: el octaedro en 4D; vértices ±1, ±i, ±j, ±k.
- Dónde surgió: conversación del canal, 2026-12-16 18:46–18:55 (artefacto "Esfera de Riemann y blow-up"); preguntas.md Q21.
- Para qué en el MGT: cuatro ejes iguales (Q21).
- Estado: solo mencionado (Baez lo enlaza).

#### Borsuk, Karol (1933). "Drei Sätze über die n-dimensionale euklidische Sphäre". (Teorema de Borsuk–Ulam)
- Datos:
  - *Fundamenta Mathematicae* 20(1) (1933): 177–190, en alemán, DOI 10.4064/fm-20-1-177-190, Zbl 0006.42403.
  - Borsuk es el autor único. El nombre "Borsuk–Ulam" se debe a que Ulam planteó el problema.
  - Ficha de IMPAN (editorial): https://www.impan.pl/en/publishing-house/journals-and-series/fundamenta-mathematicae/all/20/0/93008/drei-satze-uber-die-n-dimensionale-euklidische-sphare ; EuDML: https://eudml.org/doc/212624
- Qué dice:
  - No leí el artículo: el PDF de ICM que enlaza EuDML no se pudo abrir. El enunciado viene de Wikipedia: toda función continua de la esfera al plano "must map some pair of antipodal points to the same point"; en general, de la n-esfera a ℝⁿ.
  - Historia (Wikipedia): "The first proof was given by Karol Borsuk (1933), where the formulation of the problem was attributed to Stanisław Ulam." El problema es de Ulam; la prueba, de Borsuk.
  - Ejemplo (Wikipedia): siempre hay dos puntos opuestos de la Tierra con igual temperatura y "equal barometric pressures, assuming that both parameters vary continuously in space".
- Dónde surgió: hiperesfera-investigacion.md, §25 (Dan, punto 8.2), inciso "b. Topología"; también §26 (Dan, punto 8.4), "Predecir una pérdida antes de buscarla"; Dan pidió guardarlas, 17 dic, 07:07 ("Guarda y estudia esas referencias").
- Para qué en el MGT: la §25 lo lee así: con n = 3, toda lectura continua de la hiperesfera con 3 números confunde al menos un par q y −q; la pérdida que encontramos es forzosa, no un defecto, y para no perder hace falta el cuarto número.
- Estado: datos bibliográficos verificados (ficha de la editorial IMPAN y EuDML). Enunciado e historia verificados en fuente secundaria (Wikipedia, "Borsuk–Ulam theorem"). El texto alemán no lo leí.

#### Knill, Oliver (2023). "Mandelbulb, Mandelbrot, Mandelring and Hopfbrot".
- Datos: arXiv 2305.17848 (enviado 29 may 2023; v2, 22 jun 2023): https://arxiv.org/abs/2305.17848 . Revista y DOI no confirmados (la página de arXiv no los da; Crossref no respondió por límite del servicio de descarga).
- Qué dice:
  - §2.2: el Mandelbrot de cuaterniones "is a product of the usual Mandelbrot set with a 2-sphere". O sea, en 4D con cuaterniones se obtiene el Mandelbrot de siempre girado por una esfera.
  - §1.2: en 4D, "with the Hopf parametrization of the 3-sphere, we see the Hopf fibration [4] and get the Hopfbrot, a name coined by Paul Nylander." El Hopfbrot usa el mapa T_c(X) = X^d + c (§1.1), que eleva el radio a la d y multiplica cada ángulo por d, con las coordenadas de Hopf U(θ₁, θ₂, φ) (§1.3).
  - §1.4: "the degree d Hopfbrot in 4-dimensions contains two co-dimension-1 Mandelbulbs of degree d".
  - Knill también dice que ese "ring Mandelstuff has little in common with the Euclidean Hopfbrot defined before".
- Dónde surgió: hiperesfera-investigacion.md, §28 ("Sierpinski y Mandelbrot", Dan, nota final), bajo "Cuaterniones y 4D"; Dan pidió guardarlas, 17 dic, 07:07 ("Guarda y estudia esas referencias").
- Para qué en el MGT: la §28 lo lee así: pasar Mandelbrot a cuaterniones no añade nada nuevo; lo genuinamente 4D sería algo como el Hopfbrot. Es la única literatura encontrada que une fractales con Hopf o la hiperesfera.
- Estado: verificado (fuente leída: página de arXiv y PDF, §1.1–1.4 y §2.2).

#### Schwartz, Rich (2014). "The Spin Cover" (notas, Brown University).
- Datos: https://www.math.brown.edu/~res/M153/spin.pdf ; fechado el 29 mar 2014. El curso (M153) sale de la dirección, no del documento.
- Qué dice: "This is the 2-to-1 surjective homomorphism from SU(2) to SO(3)"; Lema 3.4: "Ψ is 2-to-1"; el núcleo: "Hence q = ±1". Cada rotación en 3D viene de dos cuaterniones unitarios opuestos.
- Dónde surgió: hiperesfera-investigacion.md, §25b (Dan, punto 8.2).
- Para qué en el MGT: el bit perdido de la hiperesfera a las rotaciones 3D; según el archivo, "solo se recupera con el camino: por dónde llegaste".
- Estado: verificado (PDF leído). El autor es Rich Schwartz; "Brown" es la universidad.

#### Wikipedia. *Versor* y *Hopf fibration*.
- Datos: https://en.wikipedia.org/wiki/Versor ; https://en.wikipedia.org/wiki/Hopf_fibration . La entrada "Hopf, invariante de" ya nombra "Hopf fibration" (con la dirección Hopf_map) pero sin esta cita.
- Qué dice:
  - Versor: "a versor is a quaternion whose norm is one, also known as a unit quaternion"; Hamilton introdujo el término en la década de 1840 y escribió el cuaternión general en forma polar. La frase "norma por versor" no aparece en palabras (la fórmula se perdió).
  - Hopf: "any two points on the 3-sphere that differ by a common complex factor map to the same point on the 2-sphere."
- Dónde surgió: hiperesfera-investigacion.md, §27, tabla y "Lectura" (Dan, punto 15).
- Para qué en el MGT: "|z| olvida la fase igual que Hopf olvida un círculo": la misma pérdida un piso más arriba (lectura del archivo).
- Estado: verificado en fuente secundaria (Wikipedia).

---

### 8. Trenzas, categorías monoidales y conmutación

#### Artin, E. (1925). *Theorie der Zöpfe*.
- Datos: Abh. Math. Sem. Univ. Hamburg 4, 47–72; DOI 10.1007/BF02950718 (comprobado hoy en Springer). Escaneo: https://webhomes.maths.ed.ac.uk/~v1ranick/papers/artinzopfe.pdf
- Qué dice: introduce el grupo de trenzas.
- Dónde surgió: MGT.md (La trenza como correspondencia, 16 dic 10:40 PM); hiperesfera-investigacion.md §8; conversación del canal, 2026-12-17 (Dan, punto 16: "Qué es eso de la trenza? Quién lo pensó?").
- Para qué en el MGT: hipótesis de correspondencia: conmutar es una isología con nombre.
- Estado: verificado (datos comprobados hoy; §8 lo daba por ficha).

#### Artin, E. (1947). *Theory of Braids*.
- Datos: Annals of Mathematics 48 (1947); https://webhomes.maths.ed.ac.uk/~v1ranick/papers/artinbraids.pdf
- Qué dice: "By a braid string we mean a curve that has precisely one point of intersection with each plane z = a"; cuerdas "without intersections".
- Dónde surgió: hiperesfera-investigacion.md §8 (17 dic).
- Para qué en el MGT: ídem.
- Estado: verificado (original abierto leído según §8).

#### Hurwitz, A. (1891). Monodromía (trenzas implícitas).
- Datos: obra no citada.
- Qué dice: tenía el grupo de trenzas implícito.
- Dónde surgió: hiperesfera-investigacion.md §8.
- Para qué en el MGT: historia de la trenza.
- Estado: verificado en fuente secundaria (Wikipedia "Braid group").

#### Joyal, A. y Street, R. (1986). *Braided Monoidal Categories*.
- Datos: https://ncatlab.org/nlab/files/JoyalStreet-BraidedMonoidal.pdf (reporte de Macquarie, 1986).
- Qué dice: "A braiding for V consists of a natural family of isomorphisms c_AB: A⊗B → B⊗A"; "A symmetry is exactly a braiding which also satisfies the symmetry condition".
- Dónde surgió: MGT.md (16 dic 10:40 PM); hiperesfera-investigacion.md §8.
- Para qué en el MGT: c: A⊗B → B⊗A como isología explícita; simétrica si dos veces da la identidad.
- Estado: verificado (original abierto leído según §8).

#### Mac Lane, S. (1963). *Natural Associativity and Commutativity*.
- Datos: Rice University Studies 49(4), octubre de 1963, pp. 29–46 (páginas según las cabeceras de la copia de INSPIRE); ficha en https://hdl.handle.net/1911/62865 (solo la ficha); texto abierto en INSPIRE (CERN): https://s3.cern.ch/inspire-prod-files-1/1e02ad81af7a278f19b217e99715a973 (comprobado hoy).
- Qué dice: origen de la coherencia de asociatividad y conmutatividad.
- Dónde surgió: hiperesfera-investigacion.md §8 ("No encontrado: el texto… solo su ficha").
- Para qué en el MGT: historia de la conmutación como isomorfismo.
- Estado: verificado (ficha en Rice y texto en INSPIRE, comprobados hoy; el archivo no lo había encontrado).

#### nLab. *Braided monoidal category*, *Symmetric monoidal category*, *Braid group*.
- Datos: https://ncatlab.org/nlab/show/braided+monoidal+category · https://ncatlab.org/nlab/show/symmetric+monoidal+category · https://ncatlab.org/nlab/show/braid+group
- Qué dice: el intercambio es un isomorfismo "called the braiding"; la simetría es estructura añadida; en dos hebras cruzar dos veces nunca regresa; las trenzas caen en permutaciones al olvidar el cruce.
- Dónde surgió: hiperesfera-investigacion.md §4 (17 dic).
- Para qué en el MGT: pregunta de Dan "la conmutación tiene isologías implícitas".
- Estado: verificado en fuente secundaria (nLab).

#### Eckmann, B. y Hilton, P. — argumento de Eckmann–Hilton.
- Datos: https://ncatlab.org/nlab/show/Eckmann-Hilton+argument (obra original no citada).
- Qué dice: dos composiciones compatibles con unidad coinciden y conmutan.
- Dónde surgió: hiperesfera-investigacion.md §4.
- Para qué en el MGT: conmutación como isología.
- Estado: verificado en fuente secundaria (nLab).

#### Aritmética de ordinales (no conmutativa).
- Datos: Wikipedia "Ordinal arithmetic": https://en.wikipedia.org/wiki/Ordinal_arithmetic ; MathWorld "Ordinal Addition": https://mathworld.wolfram.com/OrdinalAddition.html
- Qué dice: 3 + ω = ω y ω + 3 ≠ ω; 1 + ω = ω < ω + 1.
- Dónde surgió: hiperesfera-investigacion.md §4; conjuntos.md; historial.md.
- Para qué en el MGT: suma sin conmutación; el orden como información (IN-04).
- Estado: verificado en fuente secundaria (Wikipedia, MathWorld).

#### Anillos de Borromeo.
- Datos: Wikipedia "Borromean rings": https://en.wikipedia.org/wiki/Borromean_rings
- Qué dice: se sueltan cuando "any one of the three is cut or removed"; ningún par está unido.
- Dónde surgió: preguntas.md Q20 (16 dic, Dan: "más estructuras de interdependencia… como la triqueta").
- Para qué en el MGT: tríada que no se reduce a dualidades (Q20, H54).
- Estado: verificado en fuente secundaria (Wikipedia).

---

### 9. Igualdad: teoría de tipos, setoides y categorías (frontera con lógica)

#### HoTT, tipo de identidad (*Homotopy Type Theory*, libro, 2013).
- Datos: https://ncatlab.org/nlab/show/identity+type
- Qué dice: = es un camino entre dos puntos; ≠ es que no puede existir; dos caminos distintos son "igual, de otra manera".
- Dónde surgió: hiperesfera-investigacion.md §7; dependencias.md (fundamentos univalentes).
- Para qué en el MGT: cómo dibujar = y ≠ en el artefacto "Hiperesfera con dirección".
- Estado: verificado en fuente secundaria (nLab).

#### Altenkirch, T. y otros. *Observational equality, now!*
- Datos: https://people.cs.nott.ac.uk/psztxa/publ/obseqnow.pdf (año no dado).
- Qué dice: igualdad por definición (≡) y por demostración (=); la observacional "reflects the observable behaviour of values rather than their construction".
- Dónde surgió: hiperesfera-investigacion.md §2.
- Para qué en el MGT: igualdad en dos niveles (foco/forma).
- Estado: verificado (PDF leído según §2; año y coautores no verificados).

#### nLab. *Setoid*, *Principle of equivalence*, *diagonal*.
- Datos: nLab (URLs no dadas).
- Qué dice: cada conjunto trae su igualdad; una definición que no respeta la equivalencia se llama "evil"; = es la diagonal de X × X.
- Dónde surgió: hiperesfera-investigacion.md §2, §7.
- Para qué en el MGT: igualdad en dos niveles; dibujar =.
- Estado: verificado en fuente secundaria (nLab).

#### Leibniz, G. W. — identidad de los indiscernibles (como matemático-filósofo).
- Datos: SEP (entrada no especificada).
- Qué dice: "there cannot be numerical difference without extra-numerical difference".
- Dónde surgió: hiperesfera-investigacion.md §2.
- Para qué en el MGT: como 1/x distingue −0 de +0, para Leibniz no serían el mismo objeto.
- Estado: verificado en fuente secundaria (SEP).

---

### 10. Historia de los números y aritmética

#### Euclides (c. 300 a. C.). *Elementos*, libro VII (def. 1–2, 16–19) y libro V (def. 4, 5, 7).
- Datos: ed. D. E. Joyce (trad. Heath): https://mathcs.clarku.edu/~djoyce/java/elements/bookVII/bookVII.html ; https://mathcs.clarku.edu/~djoyce/elements/bookV/defV5.html
- Qué dice: el número es "una multitud compuesta de unidades"; "A square number is equal multiplied by equal…"; números planos y sus "lados"; mayor, igual y menor sin definir (teoría atribuida a Eudoxo).
- Dónde surgió: conversación del canal, 2026-12-15 (mensaje 1624: "es casi literal la definición de Euclides"); aritmetica.md §1; potencia.md; raiz.md; orden.md; preguntas.md Q10.
- Para qué en el MGT: "el foco es la unidad" (Dan, 15 dic; H1, Q10); origen de potencia, raíz y orden.
- Estado: verificado (traducción de Heath leída; el griego no).

#### Euclides (c. 300 a. C.). *Elementos*, libro I, definición 1.
- Datos: ed. D. E. Joyce (trad. Heath): https://mathcs.clarku.edu/~djoyce/elements/bookI/defI1.html
- Qué dice: "A *point* is that which has no part." Comentario de Joyce: la frase nunca se usa en las demostraciones; Euclides trata al punto como "an indivisible location".
- Dónde surgió: conversación del canal, 2026-12-18 (Dan: "0D es Punto y es Foco"); correspondencias/matematica/geometria.md; MGT.md hip. 31.
- Para qué en el MGT: isología punto (sin partes) = foco (forma sin formas dentro).
- Estado: verificado (traducción de Heath leída en la ed. de Joyce, 18 dic; el griego no).

#### Eudoxo — teoría de las proporciones.
- Datos: MacTutor "Eudoxus".
- Qué dice: base del libro V; irracionales.
- Dónde surgió: aritmetica.md; orden.md.
- Para qué en el MGT: forma que llenó √2.
- Estado: verificado en fuente secundaria (MacTutor).

#### Tradición pitagórica (s. V a. C.) — irracionalidad de √2.
- Datos: sin obra.
- Qué dice: √2 no tiene forma en los racionales.
- Dónde surgió: aritmetica.md §2.
- Para qué en el MGT: hueco de la raíz.
- Estado: solo mencionado.

#### Papiro de Rhind (c. 1650 a. C.). Fracciones egipcias.
- Datos: sin edición.
- Qué dice: racionales como forma que llenó 7 ÷ 2.
- Dónde surgió: aritmetica.md §2.
- Para qué en el MGT: cada número nuevo llenó una inversa (TR-01).
- Estado: solo mencionado.

#### *Nueve capítulos sobre el arte matemático* (China, s. II a. C.–I d. C.). Negativos.
- Datos: sin edición.
- Qué dice: primeros negativos.
- Dónde surgió: aritmetica.md §2.
- Para qué en el MGT: forma que llenó 3 − 5.
- Estado: solo mencionado.

#### Brahmagupta (628). *Brāhmasphuṭasiddhānta*.
- Datos: MacTutor "Brahmagupta": https://mathshistory.st-andrews.ac.uk/Biographies/Brahmagupta/ (comprobado hoy).
- Qué dice: "The product or quotient of a debt and a fortune is a debt" (MacTutor); los archivos citan "The product of a negative and a positive is negative, of two negatives positive"; "The product of zero multiplied by a debt or fortune is zero"; "Zero minus zero is a zero".
- Dónde surgió: conversación del canal, 2026-12-16 18:07 ("la ley distributiva (Brahmagupta, 628)"); preguntas.md Q7 (sexta parte); aritmetica.md (cero como número, 628); los hilos ("Brahmagupta 628 regla de signos").
- Para qué en el MGT: "el hueco de los signos" (por qué positivo por negativo da negativo); el cero como número que llenó un hueco (Q1).
- Estado: verificado en fuente secundaria (MacTutor, comprobado hoy, con otra traducción que no nombra; la frase de los archivos es la traducción de Plofker del verso 18.33, en Katz, ed., 2007, pp. 428–434, según Wikipedia "Brahmagupta": https://en.wikipedia.org/wiki/Brahmagupta ; sección 6).

#### *Sunzi Suanjing* (s. III–V), libro 3, problema 26. Teorema chino del resto.
- Datos: sin edición en los archivos.
- Qué dice: los restos entre módulos coprimos fijan el número.
- Dónde surgió: correspondencias/resumen.md ("El residuo como información", 16 dic); consideraciones.md (Tres caminos para recuperar); los hilos.
- Para qué en el MGT: recuperar con información de fuera (IN-02, PR-10).
- Estado: solo mencionado (sin fuente citada visible).

#### Peano, G. (1889). *Arithmetices principia, nova methodo exposita*.
- Datos: https://archive.org/details/arithmeticespri00peangoog ; Encyclopedia of Mathematics "Peano axioms": https://encyclopediaofmath.org/wiki/Peano_axioms
- Qué dice: axiomas desde el 1 (no el 0); "Signum ε significat est"; ∩ y ∪ ("et", "vel"); a Ɔ b; Λ, la clase vacía.
- Dónde surgió: conversación del canal, 2026-12-15/16 (28 menciones; 2026-12-16 05:09: "Peano empezaba en 1, no en 0 (1889)"); preguntas.md Q1, Q19 ("El MGT completo de Peano"); sistema.md; conjuntos.md; pertenencia.md, inclusion.md, interseccion.md, union.md.
- Para qué en el MGT: el primer número como única forma sin camino; dualidad de foco (primero/siguiente, Q19); "el foco es la unidad"; ∈ como isología.
- Estado: verificado (facsímil y OCR leídos según los archivos de operadores; EoM para "empezó en 1").

#### Peano, G. (1888). *Calcolo geometrico secondo l'Ausdehnungslehre di H. Grassmann*.
- Datos: título no dado; vía Cajori y Miller.
- Qué dice: primer uso de ∩ y ∪; primer espacio vectorial axiomático.
- Dónde surgió: union.md; interseccion.md; producto-punto.md; sistema.md ("Peano (1888): espacios vectoriales").
- Para qué en el MGT: historia de operadores y del álgebra lineal.
- Estado: verificado en fuente secundaria (Cajori vía Miller; MacTutor "Abstract linear spaces").

#### Peano, G. *Formulario mathematico* (tomo V, 1908).
- Datos: sin edición.
- Qué dice: el 0 como primer número; ∪ grande.
- Dónde surgió: conjuntos.md; union.md.
- Para qué en el MGT: el paso de 1 a 0.
- Estado: verificado en fuente secundaria (EoM; Miller).

#### Dedekind, R. (1888). *Was sind und was sollen die Zahlen?*
- Datos: trad. Beman, *Essays on the Theory of Numbers* (1901): https://www.gutenberg.org/files/21016/21016-pdf.pdf
- Qué dice: §2 excluye el sistema vacío; §3 "A system A is said to be part of a system S when every element of A is also element of S"; §8 unión; §17 intersección; §21, §25 Abbildung como ley y composición ("the order of the symbols φ, ψ is to be considered").
- Dónde surgió: conjuntos.md (corrección del 16 dic: la función como "Gesetz"); composicion.md; inclusion.md; interseccion.md; union.md; sistema.md (axiomas 1888); dependencias.md.
- Para qué en el MGT: transformador como ley (Q8); auditoría de definiciones originales.
- Estado: verificado (traducción de Beman leída).

#### Dedekind, R. (1872). *Stetigkeit und irrationale Zahlen*.
- Datos: trad. Beman, mismo volumen.
- Qué dice: cortaduras; leyes del orden de los racionales.
- Dónde surgió: aritmetica.md (irracionales); orden.md; dependencias.md (ℝ por cortes).
- Para qué en el MGT: forma que llenó √2; cadena de construcciones.
- Estado: verificado (traducción leída).

#### Presburger, M. (1929). Aritmética solo con suma.
- Datos: Wikipedia "Presburger arithmetic".
- Qué dice: decidible, pero no expresa la divisibilidad.
- Dónde surgió: sistema.md (Axiomas, 16 dic).
- Para qué en el MGT: suma decidible frente a producto indecidible.
- Estado: verificado en fuente secundaria (Wikipedia).

#### Skolem, T. (1933; 1934). Modelos no estándar de la aritmética.
- Datos: *Fundamenta Mathematicae* 23(1) (1934): 150–161 (EuDML 212717); el artículo de 1933, reseñado por Gödel en *Zentralblatt* 7: 193–194, sin título verificado.
- Qué dice: existen modelos no estándar.
- Dónde surgió: sistema.md.
- Para qué en el MGT: huecos de la aritmética.
- Estado: 1934 verificado (ficha EuDML); 1933 verificado en fuente secundaria (SEP "Kurt Gödel"; MacTutor).

#### Goodstein, R. (1944) y Kirby, L. y Paris, J. (1982). Teorema de Goodstein.
- Datos: Wikipedia "Goodstein's theorem": https://en.wikipedia.org/wiki/Goodstein%27s_theorem
- Qué dice: verdadero y no demostrable en la aritmética de Peano.
- Dónde surgió: conversación del canal, 2026-12-16 05:07; preguntas.md Q17.
- Para qué en el MGT: "la verdad aritmética no cabe en la demostración" (Q17).
- Estado: verificado en fuente secundaria (Wikipedia).

#### Grupo de Grothendieck (construcción de ℤ por pares).
- Datos: Wikipedia "Grothendieck group": https://en.wikipedia.org/wiki/Grothendieck_group ; notas TCD "Integers and rationals": https://www.maths.tcd.ie/~stalker/22C00/notes/8.7-integers-and-rationals.html
- Qué dice: pares (a, b) leídos como a − b; (3, 1) y (5, 3) dan el mismo 2.
- Dónde surgió: preguntas.md Q19 ("Una dualidad de foco puede generar una de forma"); dependencias.md; los hilos ("Dependencias: von Neumann, Grothendieck, Dedekind").
- Para qué en el MGT: pasar de foco a forma pierde el camino.
- Estado: verificado en fuente secundaria (Wikipedia). Grothendieck como autor: solo mencionado.

#### Weber, H. (1893), Steinitz, E. (1910), Hilbert, D. (1900). Axiomas de cuerpo y completitud.
- Datos: Wikipedia "Field (mathematics)".
- Qué dice: (+, 0, −a) y (·, 1, a⁻¹) unidas por la distributiva; 0 sin inverso porque 1 = 0 · 0⁻¹ = 0.
- Dónde surgió: sistema.md (Axiomas, 16 dic).
- Para qué en el MGT: B3 (el cero sin inverso); "los huecos aparecen donde una dualidad se rompe".
- Estado: verificado en fuente secundaria (Wikipedia).

#### Euler, L. — identidad e^{iπ} + 1 = 0.
- Datos: sin obra.
- Qué dice: junta 0, 1 e i.
- Dónde surgió: conversación del canal, 2026-12-17 02:53 ("Es casi la identidad de Euler"), a propósito de i² + 1 = 0 de MGT.md (Cinco relaciones que llevan al 0); la identidad misma no está en los archivos (sección 6).
- Para qué en el MGT: relación 1 e i juntos.
- Estado: solo mencionado.

---

### 11. Álgebra

#### Al-Juarismi (c. 820). *Kitāb al-jabr wa-l-muqābala*.
- Datos: sin edición; Miller "ROOT", "RADIX".
- Qué dice: *al-jabr* = restaurar; el término "raíz", traducido *radix* por Robert de Chester.
- Dónde surgió: algebra.md §1; raiz.md.
- Para qué en el MGT: despejar como reformar.
- Estado: verificado en fuente secundaria (Miller).

#### Viète, F. (1591). Letras para incógnitas y parámetros.
- Datos: obra no citada (*In artem analyticem isagoge*, no nombrada).
- Qué dice: notación literal.
- Dónde surgió: algebra.md §1.
- Para qué en el MGT: la incógnita como hueco con nombre.
- Estado: solo mencionado.

#### Cardano, G. (1545). *Ars Magna* (con del Ferro, Tartaglia y Ferrari).
- Datos: sin edición.
- Qué dice: fórmulas de la cúbica y la cuártica; x³ = 15x + 4 pasa por √−121.
- Dónde surgió: algebra.md §5; aritmetica.md (complejos); consideraciones.md (casos históricos, "Raíces de la cúbica").
- Para qué en el MGT: caso candidato de "descubrir la forma que falta" (IN-01).
- Estado: solo mencionado (sin fuente citada).

#### Bombelli, R. (1572). *L'Algebra*.
- Datos: MacTutor "Rafael Bombelli".
- Qué dice: reglas para √−n ("più di meno"); ∛(2 + 11i) + ∛(2 − 11i) = 4.
- Dónde surgió: raiz.md; consideraciones.md; los hilos (15 dic, caso Bombelli en IN-02).
- Para qué en el MGT: IN-01, IN-02.
- Estado: verificado en fuente secundaria (MacTutor).

#### Wessel (1799), Argand (1806) y Gauss (1831). Plano complejo.
- Datos: sin obra.
- Qué dice: representación geométrica de los complejos.
- Dónde surgió: aritmetica.md §2.
- Para qué en el MGT: forma que llenó √−1.
- Estado: solo mencionado.

#### Gauss, C. F. (1799). Teorema fundamental del álgebra.
- Datos: sin obra.
- Qué dice: todo polinomio tiene raíz en ℂ.
- Dónde surgió: algebra.md §5; preguntas.md Q13.
- Para qué en el MGT: H6/Q13 (existir sin forma escribible).
- Estado: solo mencionado.

#### Ruffini, P. (1799) y Abel, N. H. (1824). Insolubilidad de la quíntica.
- Datos: sin obra.
- Qué dice: no hay fórmula general por radicales.
- Dónde surgió: algebra.md §5–7; preguntas.md Q13; sistema.md.
- Para qué en el MGT: B1; H6/Q13; "la escalera se acaba".
- Estado: solo mencionado.

#### Galois, É. (1832). Teoría de Galois.
- Datos: sin obra.
- Qué dice: grupos que permutan raíces dicen cuándo hay fórmula.
- Dónde surgió: algebra.md §5–6; consideraciones.md IN-03; los hilos (15 dic).
- Para qué en el MGT: IN-03 (estudiar lo que deja el hueco).
- Estado: solo mencionado.

#### Noether, E. (1918). Simetría y conservación.
- Datos: sin obra.
- Qué dice: grupos de simetría y leyes de conservación.
- Dónde surgió: algebra.md §4 ("queda para el peldaño de física").
- Para qué en el MGT: invariancia como estructura.
- Estado: solo mencionado.

#### Cayley, A. (1854). *On the theory of groups, as depending on the symbolic equation θⁿ = 1*.
- Datos: citado en Groupprops: https://groupprops.subwiki.org/wiki/Historical_definitions_of_group
- Qué dice: símbolos "no en general conmutativos, pero asociativos".
- Dónde surgió: composicion.md.
- Para qué en el MGT: composición; grupo como forma de transformaciones (Q8).
- Estado: verificado en fuente secundaria (Groupprops).

#### Stone, M. H. (1936, 1938). *The theory of representations for Boolean algebras*; *The representation of Boolean algebras*.
- Datos: *Trans. AMS* 40 (1936): 37–111, DOI 10.1090/S0002-9947-1936-1501865-8 (texto en https://scispace.com/pdf/the-theory-of-representations-for-boolean-algebras-4nn8379hpy.pdf ); *Bull. AMS* 44 (1938): https://www.ams.org/bull/1938-44-12/S0002-9904-1938-06871-1/S0002-9904-1938-06871-1.pdf
- Qué dice: "one may take the logical product as ring product, and… 'symmetric difference'… as ring addition" (anillo booleano, 1938); "Boolean algebras are identical with those rings with unit in which every element is idempotent" y "a+a = 0, a = −a" (1936, pp. 38–39).
- Dónde surgió: operadores/disyuncion-exclusiva.md (frontera con lógica).
- Para qué en el MGT: ⊕ como suma módulo 2.
- Estado: verificado (1938 leído; 1936 leído en escaneo OCR, 17 dic).

#### Involución; espacio dual.
- Datos: Wikipedia "Involution (mathematics)", "Dual space".
- Qué dice: f(f(x)) = x; V y su doble dual, isomorfos solo en dimensión finita.
- Dónde surgió: preguntas.md Q19.
- Para qué en el MGT: dualidad de forma (involución) frente a dualidad de foco (H38).
- Estado: verificado en fuente secundaria (Wikipedia).

#### Wikipedia. *p-adic number*.
- Datos: https://en.wikipedia.org/wiki/P-adic_number . Atribuye su introducción a Kurt Hensel (1897).
- Qué dice: la valuación p-ádica da un valor absoluto, y "This makes the p-adic numbers a metric space, and even an ultrametric space." No encontré en la página una frase de que "cerca" signifique "diferencia divisible por una potencia alta de p".
- Dónde surgió: hiperesfera-investigacion.md, §27, tabla (Dan, punto 15).
- Para qué en el MGT: familia donde el tamaño se mide por divisibilidad ("1000 es pequeño en base 10").
- Estado: verificado en fuente secundaria (Wikipedia). El ejemplo del archivo es lectura propia.

---

### 12. Cálculo y análisis

#### Newton, I. (escrito 1671; impreso 1736). *The Method of Fluxions* (trad. Colson).
- Datos: https://dn760107.eu.archive.org/0/items/methodoffluxions00newt/methodoffluxions00newt_hocr.html
- Qué dice: "Fluents, or Flowing Quantities… Fluxions… I shall represent by the same Letters pointed thus" (§60); problemas directo e inverso.
- Dónde surgió: derivada.md; integral.md; calculo.md; conversación del canal, 2026-12-15 (mensaje 1621).
- Para qué en el MGT: definición original de derivada e integral; infinitesimales usados sin definir (C1).
- Estado: verificado (escaneo leído).

#### Newton, I. (1687). *Principia*: "razones primeras y últimas"; carta a Oldenburg (1676); *Quadratura curvarum* (1704).
- Datos: sin edición.
- Qué dice: cerca del límite sin definirlo; exponentes negativos y fraccionarios (1676); barra sobre la letra (1704).
- Dónde surgió: calculo.md; consideraciones.md (casos históricos); potencia.md; integral.md.
- Para qué en el MGT: historia de infinitesimales y potencia.
- Estado: verificado en fuente secundaria (Miller, Cajori).

#### Leibniz, G. W. (1675 ms.; 1684; 1686). *Nova methodus pro maximis et minimis*; *De geometria recondita*.
- Datos: *Acta Eruditorum*; MAA Convergence: https://old.maa.org/node/641731 · https://old.maa.org/node/641732 ; Kutateladze, arXiv:math/0701068.
- Qué dice: dx, dy (11 nov. 1675); ∫ por *omn.* (29 oct. 1675); "summae & differentiae seu ∫ & d, reciprocae sunt" (1686); ley de continuidad.
- Dónde surgió: derivada.md; integral.md; calculo.md §4; consideraciones.md.
- Para qué en el MGT: definición original; teorema fundamental como par transformar/reformar.
- Estado: verificado en fuente secundaria (MAA, Miller, Kutateladze).

#### Leibniz, G. W. (1693). Carta a L'Hôpital (determinantes).
- Datos: vía MacTutor y Miller.
- Qué dice: tres ecuaciones con dos incógnitas tienen solución si el determinante es cero; índices dobles.
- Dónde surgió: determinante.md; algebra-lineal.md.
- Para qué en el MGT: definición original del determinante.
- Estado: verificado en fuente secundaria (MacTutor; la EoM da 1678, discrepancia anotada).

#### Barrow, I. — teorema fundamental antes de Newton y Leibniz.
- Datos: sin obra.
- Qué dice: precursor.
- Dónde surgió: calculo.md §3.
- Para qué en el MGT: historia.
- Estado: solo mencionado.

#### Berkeley, G. (1734). *The Analyst*.
- Datos: https://homepages.uc.edu/~martinj/The%20Infinite/Refrence%20Papers/Berkeley_The_Analyst.pdf
- Qué dice: "Ghosts of departed Quantities"; "Hitherto I have supposed… that o is something".
- Dónde surgió: conversación del canal, 2026-12-15 (mensaje 1621); calculo.md; derivada.md; consideraciones.md.
- Para qué en el MGT: infinitesimal sin definir (C1); forma perdida y recuperada (Q9). (Berkeley es filósofo; se incluye por ser crítica interna del cálculo.)
- Estado: verificado (texto leído según derivada.md).

#### Wallis, J. (1655–1656). *De sectionibus conicis*; *Arithmetica infinitorum*.
- Datos: vía MacTutor "Infinity": https://mathshistory.st-andrews.ac.uk/HistTopics/Infinity.html
- Qué dice: introduce el símbolo ∞; índices fraccionarios; barra sobre < (1670).
- Dónde surgió: calculo.md §4; potencia.md; orden.md.
- Para qué en el MGT: el ∞ recibe nombre.
- Estado: verificado en fuente secundaria (MacTutor, Miller).

#### Taylor, B. (1715) y L'Hôpital (1696).
- Datos: sin obra.
- Qué dice: serie de Taylor; regla de L'Hôpital.
- Dónde surgió: calculo.md; consideraciones.md PR-13.
- Para qué en el MGT: PR-1 (expandir alrededor del límite); PR-13 (guardar el camino).
- Estado: solo mencionado.

#### Lagrange, J.-L. (1772; 1773; 1797). *Sur une nouvelle espèce de calcul*; tetraedro (1773); *Théorie des fonctions analytiques*.
- Datos: MAA Convergence: https://old.maa.org/node/117712 ; MacTutor (1773).
- Qué dice: "fonction dérivée"; f′x; quería el cálculo "dégagé de toute considération d'infiniment petits…"; determinante como volumen (1773).
- Dónde surgió: derivada.md; determinante.md; algebra-lineal.md ("no verifiqué en el texto de Lagrange").
- Para qué en el MGT: definición original de derivada; lectura del determinante como volumen.
- Estado: verificado en fuente secundaria (MAA, MacTutor; texto de Lagrange no leído).

#### Bolzano, B. (1817). Continuidad sin infinitesimales.
- Datos: vía SEP "Continuity and Infinitesimals" §5.
- Qué dice: diferenciales como "elementos ideales".
- Dónde surgió: calculo.md §4; sistema.md.
- Para qué en el MGT: cómo trataron 0 e ∞ los fundadores del límite.
- Estado: verificado en fuente secundaria (SEP).

#### Cauchy, A.-L. (1821). *Cours d'analyse*.
- Datos: MacTutor "Cauchy's Calculus": https://mathshistory.st-andrews.ac.uk/Extras/Cauchy_Calculus
- Qué dice: infinitesimal = variable "que tiene el cero por límite"; ∞ = límite de una variable que supera todo número.
- Dónde surgió: calculo.md §4; consideraciones.md; sistema.md; los hilos.
- Para qué en el MGT: 0 e ∞ como destinos de un camino.
- Estado: verificado en fuente secundaria (MacTutor, SEP).

#### Cauchy, A.-L. (1823). *Résumé des leçons sur le calcul infinitésimal*.
- Datos: *Œuvres*, sér. II, t. IV: https://lillonum.univ-lille.fr/files/original/6ee2fecedb1177132034856386c67ce09a422552.pdf
- Qué dice: "Cette limite, lorsqu'elle existe… on donne à la nouvelle fonction le nom de fonction dérivée"; integral definida para f continua; primera demostración ε-δ.
- Dónde surgió: derivada.md; integral.md; calculo.md.
- Para qué en el MGT: definición vigente de derivada.
- Estado: verificado (original leído).

#### Cauchy, A.-L. (1812, impreso 1815). Memoria sobre determinantes.
- Datos: vía "A case of mathematical eponymy: the Vandermonde determinant", arXiv:1204.4716.
- Qué dice: *déterminant* en sentido moderno.
- Dónde surgió: determinante.md.
- Para qué en el MGT: definición del determinante.
- Estado: verificado en fuente secundaria (arXiv 1204.4716).

#### Grabiner, J. V. (1983). *Who Gave You the Epsilon? Cauchy and the Origins of Rigorous Calculus*.
- Datos: American Mathematical Monthly 90(3), 185–194 (comprobado hoy en Claremont, que da el subtítulo "The Origins of Cauchy's Rigorous Calculus"): https://scholarship.claremont.edu/pitzer_fac_pub/122 . El PDF de Harvard (https://abel.math.harvard.edu/~knill/teaching/summer2014/exhibits/lagrange/grabiner.pdf ) no es este artículo: es "The Origins of Cauchy's Theory of the Derivative", *Historia Mathematica* 5 (1978): 379–409 (sección 6).
- Qué dice: "Delta-epsilon proofs are first found in the works of Augustin-Louis Cauchy"; caracterización δ-ε de la derivada en el *Résumé* (1823); Lagrange creía que toda función tiene un desarrollo en serie de potencias único. Que Cauchy usara ε en 1821 no está en el artículo; lo dice Freudenthal (entrada siguiente).
- Dónde surgió: calculo.md (precisión del 16 dic); derivada.md.
- Para qué en el MGT: auditoría de definiciones originales.
- Estado: verificado (ficha en Claremont y artículo leído en copia, 17 dic). "ε en 1821" no está en el artículo.

#### Freudenthal, Hans (1981). "Cauchy, Augustin-Louis", *Dictionary of Scientific Biography*, vol. 3, p. 137.
- Datos: ed. Charles C. Gillispie, Charles Scribner's Sons, Nueva York, 1981 (según la bibliografía de Katz 2021).
- Qué dice: en el *Cours d'analyse* (1821) "epsilontics still looks far away, but there is one exception": la demostración de que si f(x+1) − f(x) tiende a α, entonces f(x)/x tiende a α "is a paragon, and the first example, of epsilontics – the character ε even occurs there".
- Dónde surgió: calculo.md, tabla de la sección 1 (antes atribuido a Grabiner; corregido el 17 dic).
- Para qué en el MGT: fuente correcta del ε de 1821 en la auditoría de definiciones del cálculo.
- Estado: verificado en fuente secundaria (citado en Katz 2021, comprobado hoy). No abrí el *DSB*.

#### Katz, Mikhail G. (2021). "A two-track tour of Cauchy's *Cours*".
- Datos: arXiv 2107.00207: https://arxiv.org/abs/2107.00207
- Qué dice: cita a Freudenthal (1981, p. 137) sobre el ε de 1821. El propio Katz añade que lo típico de los argumentos ε-δ modernos no aparece en el "algebra of inequalities" de Cauchy.
- Dónde surgió: búsqueda del 17 dic para corregir calculo.md.
- Para qué en el MGT: respaldo del ε de 1821 y matiz: hay ε, no hay todavía ε-δ como hoy.
- Estado: verificado (texto leído en ar5iv, 17 dic).

#### Katz, M. G. (2021). *A two-track tour of Cauchy's Cours*.
- Datos: arXiv:2107.00207 (comprobado hoy).
- Qué dice: dos lecturas de Cauchy; Laugwitz y Katz ven infinitesimales genuinos.
- Dónde surgió: calculo.md §4.
- Para qué en el MGT: ídem. (Laugwitz: solo mencionado.)
- Estado: verificado (arXiv).

#### Kutateladze, S. S. — la definición de dy (1684).
- Datos: arXiv:math/0701068, "Excursus into the History of Calculus" (título comprobado en arXiv, 17 dic): https://arxiv.org/abs/math/0701068
- Qué dice: dx arbitraria; dy en la razón de la ordenada a la subtangente.
- Dónde surgió: derivada.md.
- Para qué en el MGT: definición original de Leibniz.
- Estado: verificado (arXiv leído, 17 dic).

#### Gauss, C. F. (1831). Carta a Schumacher.
- Datos: vía MacTutor "Infinity".
- Qué dice: protesta contra usar el infinito "como algo completo".
- Dónde surgió: calculo.md §4.
- Para qué en el MGT: quien excluyó el ∞.
- Estado: verificado en fuente secundaria (MacTutor).

#### Weierstrass, K. (década de 1860; 1872). ε-δ; función continua sin derivada.
- Datos: "Über continuirliche Functionen eines reellen Arguments, die für keinen Werth des letzeren einen bestimmten Differentialquotienten besitzen", leído en la Königliche Akademie der Wissenschaften el 18 jul 1872; impreso en *Mathematische Werke*, vol. 2 (1895), pp. 71–74 (Wikipedia, "Weierstrass function"). Du Bois-Reymond publicó un ejemplo en 1875 (MacTutor).
- Qué dice: solo números finitos; ∞ como "crece sin cota"; contraejemplo de 1872: una función continua sin derivada en ningún punto.
- Dónde surgió: calculo.md §4–6 (C2); consideraciones.md; sistema.md; derivada.md ("no verificado aquí").
- Para qué en el MGT: deja 0 e ∞ fuera del número; la intuición falla (C2).
- Estado: verificado en fuente secundaria (SEP) para ε-δ; la función de 1872: verificado en fuente secundaria (Wikipedia; MacTutor, 17 dic). El original no se leyó.

#### Riemann, B. (1854, impreso por Dedekind en 1867). *Ueber die Darstellbarkeit einer Function durch eine trigonometrische Reihe*.
- Datos: ed. Wilkins: https://emis.univie.ac.at/classics/Riemann/Trig.pdf ; ficha https://eudml.org/doc/203787
- Qué dice: "Also zuerst: Was hat man unter ∫ₐᵇ f(x) dx zu verstehen?"; integral de Riemann; reordenar una serie condicional suma cualquier número.
- Dónde surgió: integral.md; calculo.md; preguntas.md Q14.
- Para qué en el MGT: "el orden decide" (Q14, el camino); la integral pide que el camino no importe (H7).
- Estado: verificado (original leído).

#### Dirichlet, P. G. L. (1829). "Sur la convergence des séries trigonométriques qui servent à représenter une fonction arbitraire entre des limites données".
- Datos: *Journal für die reine und angewandte Mathematik* 4 (1829): 157–169 (EuDML: https://eudml.org/doc/183134 ); transcripción: https://arxiv.org/pdf/0806.1294
- Qué dice: función muy discontinua: igual a una constante c en los racionales y a otra d en los irracionales; tiene "valeurs finies et déterminées pour toute valeur de x", pero las integrales de la serie "perdroient toute signification dans ce cas". Dirichlet no dice "no integrable" (la integral de Riemann es de 1854): dice que la integral pierde sentido.
- Dónde surgió: calculo.md; integral.md ("no verificado aquí").
- Para qué en el MGT: motivo de Lebesgue.
- Estado: verificado (transcripción del original leída; ficha EuDML, 17 dic).

#### Lebesgue, H. (1901 nota; 1902 tesis). *Intégrale, longueur, aire*.
- Datos: *Annali di Matematica* (1902); MacTutor "Henri Lebesgue".
- Qué dice: la integral desde la medida; parte las salidas, no las entradas.
- Dónde surgió: integral.md; calculo.md.
- Para qué en el MGT: cambiar qué se parte cambia qué se pierde (H3).
- Estado: verificado en fuente secundaria (MacTutor, Giardino di Archimede).

#### Grandi (1703), Cesàro (1890), Abel — series divergentes.
- Datos: sin obra.
- Qué dice: 1 − 1 + 1 − …; métodos de suma.
- Dónde surgió: calculo.md (C3).
- Para qué en el MGT: la suma depende del método, que elige el fin.
- Estado: solo mencionado.

#### Cantor, G. — "bacilos del cólera".
- Datos: vía SEP "Continuity and Infinitesimals" §5.
- Qué dice: llamó a los infinitesimales "bacilos del cólera de las matemáticas".
- Dónde surgió: calculo.md §4.
- Para qué en el MGT: da forma al ∞ pero no a su recíproco.
- Estado: verificado en fuente secundaria (SEP).

#### Takens, Floris (1981). "Detecting strange attractors in turbulence".
- Datos:
  - En D. Rand y L.-S. Young (eds.), *Dynamical Systems and Turbulence, Warwick 1980*, Lecture Notes in Mathematics, vol. 898, Springer, Berlín–Heidelberg, 1981, pp. 366–381, DOI 10.1007/BFb0091924, ISBN 978-3-540-11171-9.
  - Ficha de Springer (sin páginas): https://link.springer.com/doi/10.1007/BFb0091924 ; páginas e ISBN en Crossref y en la bibliografía de Wikipedia. Copia del capítulo: https://math.ucdavis.edu/~saito/data/synchrosqueezing/takens_detect-strange-attractors-turbulence.pdf
- Qué dice:
  - Teorema 1 (p. 369): "Let M be a compact manifold of dimension m." … "it is a generic property that the map" … "is an embedding". La fórmula del mapa salió ilegible en la copia; la forma usual, x ↦ (y(x), y(φ(x)), …, y(φ^{2m}(x))) en ℝ^{2m+1}, no la leí en ella. En palabras: con una sola medición y su historia (2m + 1 valores seguidos), casi siempre se reconstruye la forma del sistema sin perder nada.
- Dónde surgió: hiperesfera-investigacion.md, §25 (Dan, punto 8.2), inciso "d. Reconstrucción"; también §26 (Dan, punto 8.4); Dan pidió guardarlas, 17 dic, 07:07 ("Guarda y estudia esas referencias").
- Para qué en el MGT: la §25 lo lee como recuperación por la historia en el tiempo ("El tiempo pone las dimensiones que faltan") y, con Whitney, como la regla de que unas 2n coordenadas bastan para no perder nada (punto 3 del registro: "Cuántas vistas hacen falta").
- Estado: verificado (fuente leída: ficha de Springer, Crossref y copia del capítulo en UC Davis, enunciado del Teorema 1 con la fórmula ilegible).

#### Whitney, Hassler (1944). "The Self-Intersections of a Smooth n-Manifold in 2n-Space".
- Datos:
  - *Annals of Mathematics*, Second Series, 45(2) (abr. 1944): 220–246, DOI 10.2307/1969265 (portada de JSTOR en https://people.math.osu.edu/davis.12/courses/6701/whitney44.pdf ; DOI en Crossref y en MaRDI; Zbl 0063.08237).
  - El mismo número trae "The Singularities of a Smooth n-Manifold in (2n − 1)-Space", 45(2), desde la p. 247 según Crossref (no confirmé la página final), DOI 10.2307/1969266. No es el del encaje en 2n.
- Qué dice:
  - No leí el cuerpo del artículo (la copia de OSU solo trae la portada de JSTOR).
  - nLab: toda variedad suave "of dimension n admits an embedding" "of smooth manifolds into the Euclidean space of dimension 2n". La única referencia de Whitney que da el nLab es "Differentiable manifolds", *Ann. Math.* 37 (1936): 645–680, no la de 1944.
  - Que el resultado en 2n es de 1944: Kirby, "The Whitney Trick" (*Celebratio Mathematica*, 2013): "Whitney developed the Whitney trick in order to embed P^p in R^{2p} [Whitney 1944]". Y Whitney mismo (Duke, 1943, p. 161) lo anuncia: "any smooth n-manifold may be imbedded in (2n)-space".
- Dónde surgió: hiperesfera-investigacion.md, §25 (Dan, punto 8.2), inciso "f. Datos"; Dan pidió guardarlas, 17 dic, 07:07 ("Guarda y estudia esas referencias").
- Para qué en el MGT: la §25 lo lee con Takens: unas 2n coordenadas bastan para meter una forma de n dimensiones sin perder nada.
- Estado: datos verificados (portada de JSTOR y Crossref). Enunciado verificado en fuente secundaria (nLab; Kirby 2013; anuncio de Whitney 1943). No leí la prueba de 1944.

---

### 13. Potencia, raíz y logaritmo

#### Napier, J. (1614). *Mirifici Logarithmorum Canonis Descriptio* (trad. E. Wright, 1616).
- Datos: ed. I. Bruce: https://www.17centurymaths.com/contents/napier/rbonnapier.pdf
- Qué dice: "The Logarithme therefore of any sine is a number very nearly expressing the line, which increased equally…"; el logaritmo del seno total es cero.
- Dónde surgió: logaritmo.md (16 dic).
- Para qué en el MGT: definición original del logaritmo.
- Estado: verificado (traducción leída; el latín no).

#### Bürgi, J. (1620). *Arithmetische und Geometrische Progress Tabulen*.
- Datos: MacTutor "Jost Bürgi"; MAA Convergence https://old.maa.org/node/117602
- Qué dice: dos progresiones, razón 1.0001.
- Dónde surgió: logaritmo.md.
- Para qué en el MGT: ídem.
- Estado: verificado en fuente secundaria (MacTutor, MAA).

#### Briggs, H. (1617; 1624). *Logarithmorum chilias prima*; *Arithmetica logarithmica*.
- Datos: MacTutor "Henry Briggs".
- Qué dice: log 1 = 0; base 10.
- Dónde surgió: logaritmo.md.
- Para qué en el MGT: la base es una elección, no una propiedad.
- Estado: verificado en fuente secundaria (MacTutor).

#### Euler, L. (1748). *Introductio in analysin infinitorum*, cap. VI, §96–103.
- Datos: latín y trad. I. Bruce: https://www.17centurymaths.com/contents/euler/introductiontoanalysisvolone/ch6vol1.pdf
- Qué dice: "iste autem valor ipsius z… vocari solet Logarithmus ipsius y" (§102); a⁰ = 1; "cum radicum extractio semper valores multiformes producat"; función como "expresión analítica compuesta de cualquier manera".
- Dónde surgió: logaritmo.md; potencia.md; raiz.md; composicion.md (vía MacTutor "The function concept").
- Para qué en el MGT: definiciones vigentes; elegir una rama pide un fin (H4).
- Estado: verificado (original leído).

#### Euler, L. (escrito 1747; publicado 1751). E168 (logaritmos de negativos e imaginarios).
- Datos: trad. inglesa https://old.maa.org/sites/default/files/images/upload_library/1/Langton-e168.pdf ; ficha https://scholarlycommons.pacific.edu/euler-works/168
- Qué dice: infinitos valores complejos del logaritmo.
- Dónde surgió: logaritmo.md; aritmetica.md.
- Para qué en el MGT: elegir entre candidatas (PR-10).
- Estado: verificado (traducción leída).

#### Leibniz y Johann Bernoulli — logaritmo de un negativo.
- Datos: sin obra.
- Qué dice: imaginario (Leibniz); igual al del positivo (Bernoulli).
- Dónde surgió: logaritmo.md.
- Para qué en el MGT: historia de la controversia.
- Estado: solo mencionado.

#### Stifel (1544), Descartes (1637), Chuquet (1484). Exponente y notación.
- Datos: *Arithmetica integra*; *La Géométrie*; vía Miller/Cajori: https://mathshistory.st-andrews.ac.uk/Miller/mathsym/operation/
- Qué dice: *exponens*; "aa ou a2 pour multiplier a par soi-même…" (Descartes, citado por Cajori).
- Dónde surgió: potencia.md.
- Para qué en el MGT: el exponente pasó de nombre a variable (H3, Q8).
- Estado: verificado en fuente secundaria (Miller, Cajori).

#### Rudolff (1525), Girard (1629), Rolle (1690). Signo √.
- Datos: *Die Coss*; vía Miller.
- Qué dice: signo √; índice dentro del signo.
- Dónde surgió: raiz.md.
- Para qué en el MGT: historia de la raíz.
- Estado: verificado en fuente secundaria (Miller).

#### Oughtred (1647), Kepler (1624), Stringham (1893). Notación log, ln.
- Datos: vía Miller.
- Qué dice: log sin punto; ln.
- Dónde surgió: logaritmo.md.
- Para qué en el MGT: historia de notación.
- Estado: verificado en fuente secundaria (Miller).

#### Knuth, D. E. (1992). *Two notes on notation*.
- Datos: arXiv:math/9205211
- Qué dice: §1: "Most mathematicians agreed that 0⁰ = 1", pero Cauchy (1821) lo puso entre las formas indeterminadas; quien quiera que el teorema del binomio valga "must believe that 0⁰ = 1"; la polémica de Libri y Möbius (1830–1834).
- Dónde surgió: potencia.md (Fuentes).
- Para qué en el MGT: 0⁰ como convención.
- Estado: verificado (arXiv leído, 17 dic).

#### Encyclopedia of Mathematics. *Root*.
- Datos: https://encyclopediaofmath.org/wiki/Root
- Qué dice: "An n-th root of a number a is a number x = a^(1/n) whose n-th power xⁿ is equal to a."
- Dónde surgió: raiz.md.
- Para qué en el MGT: definición vigente.
- Estado: verificado en fuente secundaria (EoM).

#### Wikipedia. *Decibel*.
- Datos: https://en.wikipedia.org/wiki/Decibel
- Qué dice: "The decibel (symbol: dB) is a relative unit of measurement equal to one tenth of a bel (B)"; "It expresses the ratio of two values of a power or root-power quantity on a logarithmic scale"; "a change in power by a factor of 10 corresponds to a 10 dB change in level."
- Dónde surgió: hiperesfera-investigacion.md, §27, tabla (Dan, punto 15).
- Para qué en el MGT: escala logarítmica como puente sin pérdida (+10 dB = 10 veces).
- Estado: verificado en fuente secundaria (Wikipedia). pH y Richter, por analogía, siguen sin verificar.

---

### 14. Álgebra lineal y producto interior

#### Seki Kōwa (1683). Determinantes sin nombre.
- Datos: vía MacTutor "Matrices and determinants": https://mathshistory.st-andrews.ac.uk/HistTopics/Matrices_and_determinants/
- Qué dice: hasta 5 × 5.
- Dónde surgió: determinante.md; algebra-lineal.md.
- Para qué en el MGT: definición original.
- Estado: verificado en fuente secundaria (MacTutor).

#### Cramer, G. (1750). *Introduction à l'analyse des lignes courbes algébriques*.
- Datos: vía MacTutor.
- Qué dice: regla para n ecuaciones, sin demostración.
- Dónde surgió: determinante.md.
- Para qué en el MGT: ídem.
- Estado: verificado en fuente secundaria (MacTutor).

#### Vandermonde y Laplace (1771–1772, impreso 1776).
- Datos: arXiv:1204.4716.
- Qué dice: *résultant*; desarrollo de Laplace.
- Dónde surgió: determinante.md.
- Para qué en el MGT: ídem.
- Estado: verificado en fuente secundaria (arXiv 1204.4716).

#### Gauss, C. F. (1801). *Disquisitiones arithmeticae*.
- Datos: cita en Miller "Words (D)": https://mathshistory.st-andrews.ac.uk/Miller/mathword/d ; Casselman: https://personal.math.ubc.ca/~cass/siegel/gauss-da.pdf
- Qué dice: "Numerum bb − ac… determinantem huius formae uocabimus".
- Dónde surgió: determinante.md.
- Para qué en el MGT: la palabra *determinans*.
- Estado: verificado en fuente secundaria (Miller, Casselman).

#### Cayley, A. (1841). Barras verticales del determinante.
- Datos: vía Miller.
- Qué dice: notación |A|.
- Dónde surgió: determinante.md.
- Para qué en el MGT: historia.
- Estado: verificado en fuente secundaria (Miller; EoM le atribuye el sentido moderno, discrepancia anotada).

#### Weierstrass, K. (publicado 1903). *Zur Determinantentheorie*.
- Datos: *Lexikon der Mathematik*: https://www.spektrum.de/lexikon/mathematik/determinante-einer-matrix/1796
- Qué dice: definición axiomática.
- Dónde surgió: determinante.md.
- Para qué en el MGT: definición vigente.
- Estado: verificado en fuente secundaria (Lexikon).

#### Sylvester, J. J. (1884). Rango y nulidad.
- Datos: Wikipedia "Rank–nullity theorem".
- Qué dice: dimensión = rango + nulidad.
- Dónde surgió: algebra-lineal.md §2; sistema.md.
- Para qué en el MGT: balance exacto de información (Q15, PR-10).
- Estado: verificado en fuente secundaria (Wikipedia).

#### Beltrami (1873) y Jordan (1874). Valores singulares; Jordan (1870), forma de Jordan.
- Datos: sin obra.
- Qué dice: girar, estirar, girar; bloques que no se separan.
- Dónde surgió: algebra-lineal.md §2, §3 (L2).
- Para qué en el MGT: cuánto se pierde y en qué dirección.
- Estado: solo mencionado.

#### Turing, A. (1948). Número de condición.
- Datos: obra no citada.
- Qué dice: nombró el número de condición.
- Dónde surgió: algebra-lineal.md §2 (L3).
- Para qué en el MGT: conserva en teoría, pierde en la práctica.
- Estado: solo mencionado.

#### Moore (1920) y Penrose (1955). Pseudoinversa.
- Datos: sin obra.
- Qué dice: de las infinitas, la más pequeña; si no hay, la más cercana.
- Dónde surgió: algebra-lineal.md §3.
- Para qué en el MGT: "reformar con fin".
- Estado: solo mencionado.

#### Legendre (1805), Gauss (1809), Piazzi (1801). Mínimos cuadrados y Ceres.
- Datos: sin obra.
- Qué dice: Gauss predijo dónde reaparecería Ceres.
- Dónde surgió: algebra-lineal.md; consideraciones.md (casos históricos).
- Para qué en el MGT: forma perdida recuperada (IN-01).
- Estado: solo mencionado.

#### Hilbert (1904–1910) y von Neumann (1927, 1929). Espacios de Hilbert.
- Datos: "Quantum theory and functional analysis", arXiv:1911.06630.
- Qué dice: espacio de Hilbert abstracto con producto interior (von Neumann, 1927); notación (f, g) (1929).
- Dónde surgió: algebra-lineal.md (L4); producto-punto.md.
- Para qué en el MGT: dimensión infinita.
- Estado: verificado en fuente secundaria (arXiv 1911.06630).

#### Grassmann, H. (1844; 1862). *Die Ausdehnungslehre*.
- Datos: MacTutor "Abstract linear spaces"; "From Grassmann complements to Hodge-duality", arXiv:2003.10728.
- Qué dice: producto escalar (1844); producto interior [A | B] (1862).
- Dónde surgió: producto-punto.md.
- Para qué en el MGT: definición original.
- Estado: verificado en fuente secundaria (MacTutor, arXiv 2003.10728).

#### Gibbs, J. W. (1881–1884). *Elements of Vector Analysis*; Gibbs y Wilson (1901), *Vector Analysis*.
- Datos: https://archive.org/download/elementsvectora00gibb/elementsvectora00gibb.pdf
- Qué dice: "The direct product of α and β (written α.β) is the scalar quantity…"; nombre *dot product* (1901).
- Dónde surgió: producto-punto.md.
- Para qué en el MGT: definición original; signo opuesto al de Hamilton.
- Estado: verificado (original leído).

#### Heaviside, O. — producto escalar por yuxtaposición.
- Datos: "Heaviside versus Gibbs", arXiv:2010.09679.
- Qué dice: escribía ab.
- Dónde surgió: producto-punto.md.
- Para qué en el MGT: notación.
- Estado: verificado en fuente secundaria (arXiv 2010.09679).

#### Bishop, Christopher M. (2006). *Pattern Recognition and Machine Learning*, §12.1 "Principal Component Analysis".
- Datos: Springer, 2006 (ficha de la biblioteca de K. Potter, Utah: https://www.sci.utah.edu/~kpotter/Library/Papers/bishop:2006:PRML/index.html ). Extracto leído: https://ucilnica.fri.uni-lj.si/pluginfile.php/892/course/section/510/bishop-pca.pdf , cap. 12 "Continuous Latent Variables", pp. 561–566. El extracto no imprime título ni autor.
- Qué dice: PCA es "the orthogonal projection of the data onto a lower dimensional linear space … such that the variance of the projected data is maximized"; la distorsión es "simply the sum of the eigenvalues of those eigenvectors that are orthogonal to the principal subspace". Lo que pierdes al proyectar es la suma de los valores propios que descartas.
- Dónde surgió: hiperesfera-investigacion.md, §25f (Dan, punto 8.2).
- Para qué en el MGT: "el caso ideal: dice con un número cuánto perdiste" (cuarta anotación).
- Estado: verificado en fuente secundaria (ficha de Utah para el libro). Las citas son del extracto leído; que el extracto sea de Bishop se deduce del capítulo y la numeración, no lo imprime.

---

### 15. Teoría de conjuntos y transfinitos

#### Cantor, G. (1874–1897). Infinito actual: cardinales y ordinales transfinitos.
- Datos: sin obra única.
- Qué dice: infinito actual.
- Dónde surgió: calculo.md §4; conjuntos.md; conversación del canal (9 menciones, desde 2026-12-16).
- Para qué en el MGT: da forma al ∞.
- Estado: verificado en fuente secundaria (SEP).

#### Cantor, G. (1878). Hipótesis del continuo.
- Datos: Wikipedia "Continuum hypothesis"; SEP "The Continuum Hypothesis".
- Qué dice: cuántas partes tiene ℕ en la escala de los alefs.
- Dónde surgió: conjuntos.md (S3); conjunto-potencia.md; sistema.md.
- Para qué en el MGT: los axiomas no deciden todo.
- Estado: verificado en fuente secundaria (Wikipedia, SEP).

#### Cantor, G. (1883). *Grundlagen einer allgemeinen Mannichfaltigkeitslehre*.
- Datos: título no dado; Wikipedia "Ordinal number"; SEP "The Early Development of Set Theory".
- Qué dice: separa cardinal y ordinal; lo absoluto solo puede reconocerse, nunca conocerse.
- Dónde surgió: conjuntos.md §3, §5; consideraciones.md (Precedentes del fondo sin forma).
- Para qué en el MGT: el fondo que no cabe como forma (Q18, H13); "cuántos" frente a "en qué lugar".
- Estado: verificado en fuente secundaria (SEP, Wikipedia).

#### Cantor, G. (1890–91). *Über eine elementare Frage der Mannigfaltigkeitslehre*.
- Datos: Jahresbericht der DMV 1, 75–78; traducción Stony Brook MAT 336: https://math.stonybrook.edu/~tony/archive/336f06/cantor/cantor.html ; EuDML https://eudml.org/doc/144383
- Qué dice: con L = [0, 1] y M las funciones de L en {0, 1}, M tiene potencia mayor; las potencias no tienen máximo.
- Dónde surgió: conjuntos.md (corregido dos veces el 16 dic); conjunto-potencia.md; operadores/resumen.md; los hilos ("lo probó con el intervalo [0, 1]").
- Para qué en el MGT: escalera de infinitos sin último peldaño (0/∞ no es un par en conjuntos); H6, Q13.
- Estado: verificado (traducción leída; ficha EuDML).

#### Cantor, G. (1895). *Beiträge zur Begründung der transfiniten Mengenlehre*.
- Datos: *Mathematische Annalen* 46 (1895): 481–512 (EoM, "Partially ordered set"); trad. francesa de Marotte: https://fr.wikisource.org/wiki/Sur_les_fondements_de_la_th%C3%A9orie_des_ensembles_transfinis/Premier_article
- Qué dice: §1 reunión de conjuntos "que no tienen ningún elemento común"; §4 Belegung (N | M) con cardinal aᵇ; §7 conjunto "simplement ordonné": de dos elementos cualesquiera uno tiene el rango más bajo, y el rango es transitivo. La EoM: "An accurate definition of a totally ordered set was first given by G. Cantor" en esta obra.
- Dónde surgió: union.md; conjunto-potencia.md; orden.md.
- Para qué en el MGT: la unión original era disjunta (PR-2).
- Estado: verificado (traducción leída); la atribución del orden total: verificado (EoM y §7 de la traducción, 17 dic).

#### Cantor, G. (1899). Carta a Dedekind (multiplicidad inconsistente) y el Absoluto.
- Datos: Wikipedia "Absolute infinite"; SEP "The Early Development of Set Theory"; Gutschmidt y Carl (2024), Cantor y Cusa: https://link.springer.com/article/10.1007/s11153-023-09897-8
- Qué dice: el sistema de todos los ordinales es "una multiplicidad inconsistente, absolutamente infinita"; "no admite ningún tipo de determinación"; "en Dios"; llamó a su Absoluto el máximo absoluto de Cusa.
- Dónde surgió: conjuntos.md; consideraciones.md (Precedentes del fondo sin forma; tabla de formalización); preguntas.md Q18; los hilos (16 dic).
- Para qué en el MGT: precedente del fondo; lo único que sobrevivió es una prueba de que ninguna forma lo alcanza (Q18, H13).
- Estado: verificado en fuente secundaria (SEP, Wikipedia, Gutschmidt y Carl).

#### Zermelo, E. (1908). *Untersuchungen über die Grundlagen der Mengenlehre I*.
- Datos: Math. Ann. 65; EuDML https://eudml.org/doc/158344 ; axiomas citados en Wikipedia alemana "Zermelo-Mengenlehre": https://de.wikipedia.org/wiki/Zermelo-Mengenlehre ; SEP "Zermelo's Axiomatization of Set Theory".
- Qué dice: Axioma III (separación); IV: "Jeder Menge T entspricht eine zweite Menge UT, welche alle Untermengen von T…"; V (unión); ε como relación fundamental sin definir; "there cannot be a universal set" (SEP).
- Dónde surgió: conjuntos.md; conjunto-potencia.md; pertenencia.md; inclusion.md; union.md; interseccion.md; preguntas.md Q18; conversación del canal, 2026-12-16.
- Para qué en el MGT: separar es enfocar (corregido el 16 dic); no hay conjunto universal (S2).
- Estado: verificado en fuente secundaria (Wikipedia alemana, SEP; original no leído). Zermelo 1930 ("plenamente determinado"): verificado en fuente secundaria (SEP).

#### Fraenkel y Skolem (1922). Axioma de reemplazo; ZFC.
- Datos: Wikipedia "Zermelo–Fraenkel set theory".
- Qué dice: "Formally, ZFC is a one-sorted theory in first-order logic".
- Dónde surgió: sistema.md; dependencias.md.
- Para qué en el MGT: base común (dependencias).
- Estado: verificado en fuente secundaria (Wikipedia).

#### von Neumann, J. (1923). *Zur Einführung der transfiniten Zahlen*.
- Datos: Acta Sci. Math. (Szeged) 1 (1923): 199–208 (ficha de HS Augsburg: https://glossar.hs-augsburg.de/Von_Neumann,_J._(1923):_Zur_Einf%C3%BChrung_der_transfiniten_Zahlen ; bibliografía de la SEP, según la entrada de Lógica).
- Qué dice: 0 = ∅, 1 = {∅}, 2 = {∅, {∅}}; ordinales como el conjunto de los anteriores.
- Dónde surgió: conversación del canal, 2026-12-15 (mensaje 1672: "von Neumann construye los números desde el vacío"); conjuntos.md; preguntas.md Q10, Q19; dependencias.md; los hilos.
- Para qué en el MGT: formas más puras que el número; "la unidad es la primera forma que envuelve al fondo" (lectura); dualidad de foco ∅ y x ∪ {x}.
- Estado: verificado en fuente secundaria (SEP "Set Theory", Wikipedia "Ordinal number"; título y páginas en la ficha de HS Augsburg, 17 dic).

#### von Neumann (1925), Bernays (1937), Gödel (1940). Clases propias (NBG).
- Datos: SEP "Set Theory"; von Neumann, *J. reine angew. Math.* 154 (1925): 219–240 (EuDML 149573); Bernays, *JSL* 2(1) (1937): 65–77; Gödel, Annals of Mathematics Studies 3 (1940).
- Qué dice: V contiene pero no puede ser contenida.
- Dónde surgió: conjuntos.md; consideraciones.md (tabla de formalización).
- Para qué en el MGT: lo más cerca que llegan las matemáticas al fondo (H13).
- Estado: verificado en fuente secundaria (SEP; Wikipedia); fichas verificadas (EuDML, Cambridge, 17 dic).

#### Lévy, A. (1960) y Montague, R. Principios de reflexión; Welch, P. y Horsten, L., *Reflecting on Absolute Infinity*.
- Datos: https://people.maths.bris.ac.uk/~mapdw/AbsInf-submitted.pdf (año no dado).
- Qué dice: ninguna fórmula distingue a V de un conjunto V_α; se usa para justificar cardinales grandes.
- Dónde surgió: consideraciones.md (tabla "Qué se formalizó", 16 dic); los hilos ("lo único que sobrevivió fue un teorema").
- Para qué en el MGT: el fondo inconocible como teorema.
- Estado: verificado en fuente secundaria (Welch y Horsten). Lévy y Montague: solo mencionados.

#### Cohen, P. (1963) y Gödel (1938/1940). Independencia de la hipótesis del continuo.
- Datos: SEP "The Continuum Hypothesis".
- Qué dice: consistente (Gödel) y su negación también (Cohen).
- Dónde surgió: conjuntos.md; sistema.md.
- Para qué en el MGT: S3.
- Estado: verificado en fuente secundaria (SEP, Wikipedia).

#### Russell (1901; carta a Frege del 16 jun. 1902). Paradoja de Russell.
- Datos: SEP "Russell's Paradox".
- Qué dice: el conjunto de los conjuntos que no se contienen.
- Dónde surgió: conjuntos.md; preguntas.md Q18; conversación del canal, 2026-12-16.
- Para qué en el MGT: S1; por qué Zermelo separa dentro de un conjunto dado. (Frontera con lógica.)
- Estado: verificado en fuente secundaria (SEP).

#### Kuratowski, K. (1921). Par ordenado.
- Datos: sin obra.
- Qué dice: (a, b) = {{a}, {a, b}}.
- Dónde surgió: conjuntos.md; consideraciones.md PR-9.
- Para qué en el MGT: guardar el orden que {a, b} pierde.
- Estado: solo mencionado (conjuntos.md lo da por coincidente con la definición, sin citar la obra).

#### Banach y Tarski (1924).
- Datos: SEP "Set Theory".
- Qué dice: una bola se rearma en dos.
- Dónde surgió: conjuntos.md (S4).
- Para qué en el MGT: la elección da formas no construibles.
- Estado: verificado en fuente secundaria (SEP).

#### Aczel, P. (1988). Conjuntos sin fundación.
- Datos: sin obra (*Non-Well-Founded Sets*, no nombrado).
- Qué dice: devuelven la autorreferencia.
- Dónde surgió: conjuntos.md (S5).
- Para qué en el MGT: S5.
- Estado: solo mencionado (conjuntos.md dice "coinciden con la definición" sin citar la obra).

#### Burali-Forti — paradoja de los ordinales.
- Datos: Wikipedia "Ordinal number".
- Qué dice: no hay conjunto de todos los ordinales.
- Dónde surgió: conjuntos.md (Fuentes).
- Para qué en el MGT: ídem.
- Estado: solo mencionado.

#### Hausdorff, F. (1914). *Grundzüge der Mengenlehre*.
- Datos: EoM "Partially ordered set"; MacTutor "Felix Hausdorff".
- Qué dice: primera formulación clara de orden parcial.
- Dónde surgió: orden.md.
- Para qué en el MGT: isologías con dirección; formas incomparables.
- Estado: verificado en fuente secundaria (EoM).

#### Jevons, W. S. (1864). *Pure Logic* (unión inclusiva).
- Datos: SEP "The Algebra of Logic Tradition".
- Qué dice: cambia la suma de Boole por la unión sin restricción; carta a Boole (1863).
- Dónde surgió: union.md; conjuntos.md; consideraciones.md PR-2.
- Para qué en el MGT: la unión actual pierde "si estaba en los dos". (Jevons es lógico; se incluye por la unión de conjuntos.)
- Estado: verificado en fuente secundaria (SEP).

#### Gergonne (1816–1817), Bourbaki (1939; 1944; 1949), Cajori y Miller — signos de conjuntos y composición.
- Datos: Gergonne, "Variétés. Essai de dialectique rationnelle", *Annales de mathématiques pures et appliquées* 7 (1816–1817): 189–228 (Numdam: https://numdam.org/item/AMPA_1816-1817__7__189_0/ ). Miller, "Earliest Uses of Symbols of Set Theory and Logic": https://mathshistory.st-andrews.ac.uk/Miller/mathsym/set/ ; respuesta de Math Stack Exchange (2012) reenviada: https://mail-archive.com/chat@forums.jsoftware.com/msg03841.html
- Qué dice: C de Gergonne (*contient*); ∉ de Bourbaki (1939); ∘ en Bourbaki (1944, 1949).
- Dónde surgió: inclusion.md; pertenencia.md; composicion.md.
- Para qué en el MGT: auditoría de signos.
- Estado: Gergonne y ∉: verificado en fuente secundaria (Miller). Título del artículo de Gergonne: verificado (Numdam, EuDML, 17 dic). ∘ de Bourbaki: no verificado (solo Math Stack Exchange, vía copia; Miller y Wikipedia no lo traen; el sitio de Math Stack Exchange no abrió).

#### Lawvere, F. W. (1964). ETCS; y (1991) objeto inicial y terminal como "non Being" y "pure Being".
- Datos: Wikipedia "Elementary Theory of the Category of Sets"; nLab "Aufhebung".
- Qué dice: "The resulting theory is weaker than ZFC"; ∅ inicial, punto terminal. Lawvere (1991) llama al terminal "pure Being" y al inicial "non Being"; leerlos como el ser y la nada de Hegel, con ∅ → X → *, es del nLab (sección 6).
- Dónde surgió: dependencias.md; consideraciones.md (Precedentes del fondo); preguntas.md Q1.
- Para qué en el MGT: otras bases; la pareja ∅ y punto.
- Estado: verificado en fuente secundaria (Wikipedia, nLab).

---

### 16. Orden y composición

#### Harriot, T. (póstumo, 1631). *Artis Analyticae Praxis*.
- Datos: vía Miller "Earliest Uses of Symbols of Relation": https://mathshistory.st-andrews.ac.uk/Miller/mathsym/relation/
- Qué dice: "Signum minoritatis ut a < b significet a minorem quam b"; los signos no están en sus manuscritos (Seltman y Mizzy).
- Dónde surgió: orden.md.
- Para qué en el MGT: definición original de ≤.
- Estado: verificado en fuente secundaria (Miller).

#### Bouguer (1734) — ≦ y ≧.
- Datos: vía Miller.
- Qué dice: dos barras debajo.
- Dónde surgió: orden.md.
- Para qué en el MGT: notación.
- Estado: verificado en fuente secundaria (Miller).

#### Leibniz (c. 1690) — axiomas del orden.
- Datos: EoM "Partially ordered set".
- Qué dice: consideró estos axiomas.
- Dónde surgió: orden.md ("no lo verifiqué en la fuente primaria").
- Para qué en el MGT: historia.
- Estado: verificado en fuente secundaria (EoM; primaria no verificada).

---

### 17. Obras de referencia generales usadas en todo el campo

#### Miller, J. *Earliest Uses of Mathematical Symbols / Words* (MacTutor).
- Datos: https://mathshistory.st-andrews.ac.uk/Miller/ (secciones set, calculus, operation, relation, matrices, functions, words D, E, R).
- Qué dice: primeros usos de signos y palabras.
- Dónde surgió: todos los archivos de operadores.
- Para qué en el MGT: auditoría de definiciones originales (regla de Dan, 15 dic 7:02 PM).
- Estado: verificado en fuente secundaria (es la fuente secundaria misma).

#### Cajori, F. *A History of Mathematical Notations* (vol. 2, p. 298 citado).
- Datos: citado vía Miller.
- Qué dice: ∪ de Peano; barra de Newton "was never popular, even in England".
- Dónde surgió: union.md; integral.md; potencia.md; inclusion.md.
- Para qué en el MGT: ídem.
- Estado: verificado en fuente secundaria (Miller).

#### MacTutor History of Mathematics; Encyclopedia of Mathematics; SEP; nLab; Wikipedia.
- Datos: varias páginas (Infinity, Functions, Matrices and determinants, Abstract linear spaces; EoM Determinant, Inner product, Boolean ring; SEP Continuity, Set Theory, Infinity; nLab varias).
- Qué dice: fuente de casi todas las fechas históricas.
- Dónde surgió: todos los archivos de correspondencias/matematica y operadores.
- Para qué en el MGT: auditoría de definiciones.
- Estado: verificado en fuente secundaria.

---

### 18. Topología: pérdida forzosa y contadores (χ)

#### Ye, Songyu (2025). "Serre Spectral Sequence" (notas de lectura, Berkeley).
- Datos: https://s-ye.github.io/tex/berkeley/reading_notes/sss.pdf ; fechado el 27 oct 2025.
- Qué dice: "Assuming the conditions above, χ(E) = χ(B)χ(F) for a Serre fibration F → E → B"; y, en la prueba, "since coverings multiply χ by d". La característica de Euler del espacio total es el producto de la de la base y la de la fibra; una cubierta de d hojas multiplica χ por d.
- Dónde surgió: hiperesfera-investigacion.md, §25b (Dan, punto 8.2).
- Para qué en el MGT: χ como "contador de pérdida ya hecho" (punto 4 de las cinco anotaciones: cuánto se pierde).
- Estado: verificado (PDF leído). Son notas de estudiante, no un texto publicado; el resultado clásico no se cotejó en un libro.

---

### 19. Reconstrucción desde proyecciones

#### Radon, Johann (1917). "Über die Bestimmung von Funktionen durch ihre Integralwerte längs gewisser Mannigfaltigkeiten".
- Datos: *Berichte über die Verhandlungen der Sächsischen Akademie der Wissenschaften* 69 (1917): 262–277, según la bibliografía de la Encyclopedia of Mathematics, entrada "Radon transform" (autor R. A. Minlos): https://encyclopediaofmath.org/wiki/Radon_transform
- Qué dice (EoM): el problema es "the recovery of a function f from the values of its integrals calculated over all hyperplanes". Recuperar una función sabiendo sus sumas sobre todos los planos.
- Dónde surgió: hiperesfera-investigacion.md, §25d (Dan, punto 8.2).
- Para qué en el MGT: "cuántas vistas hacen falta: muchas (Radon)"; deshacer una lectura 3D de algo 4D con varias lecturas (§26).
- Estado: verificado en fuente secundaria (Encyclopedia of Mathematics). El artículo de 1917 no se abrió.

#### Wikipedia. *Projection-slice theorem* (Fourier slice theorem).
- Datos: https://en.wikipedia.org/wiki/Fourier_slice_theorem . El artículo lo atribuye a Ronald N. Bracewell (1956), "Strip integration in radio astronomy", *Australian Journal of Physics* 9(2): 198–217, doi 10.1071/PH560198 (según el artículo; no abierto).
- Qué dice: el teorema "states that the results of the following two calculations are equal": proyectar y transformar en 1D es lo mismo que transformar en 2D y cortar una rebanada por el origen. En tomografía, "these slices can be interpolated to build up a complete Fourier transform of that density."
- Dónde surgió: hiperesfera-investigacion.md, §25d (Dan, punto 8.2).
- Para qué en el MGT: cada vista pierde, pero muchas vistas juntas recuperan el todo.
- Estado: verificado en fuente secundaria (Wikipedia).

#### Smith, Kennan T.; Solmon, Donald C.; Wagner, Sheldon L. (1977). "Practical and mathematical aspects of the problem of reconstructing objects from radiographs".
- Datos: *Bulletin of the American Mathematical Society* 83 (1977): 1227–1270 (ficha de la AMS): https://www.ams.org/journals/bull/1977-83-06/S0002-9904-1977-14406-6/ . La ficha deja vacío el DOI.
- Qué dice: no leído. La ficha no tiene resumen.
- Dónde surgió: hiperesfera-investigacion.md, §25d, como "No encontrado" (Dan, punto 8.2).
- Para qué en el MGT: sería la fuente de que un número finito de proyecciones no basta.
- Estado: no verificado (ficha de la AMS leída; el texto del artículo no se abrió; la frase sobre proyecciones finitas sigue sin cita).

---

### 20. Teoría de la información y muestreo

#### Xie, Yao. "Lecture 4: Data-processing, Fano" (ECE587, Information Theory, Duke University).
- Datos: https://www2.isye.gatech.edu/%7Eyxie77/ece587/Lecture4.pdf . Sin fecha en el documento. El curso es de Duke aunque el archivo está en Georgia Tech.
- Qué dice: "If X → Y → Z, then the I(X; Y ) ≥ I(X;Z), I(Y ;Z) ≥ I(X;Z)"; "No clever manipulation of the data can improve inference"; un estadístico suficiente "contains all information in X about θ". Procesar no añade información; un buen resumen no pierde nada respecto a la pregunta.
- Dónde surgió: hiperesfera-investigacion.md, §25e (Dan, punto 8.2).
- Para qué en el MGT: "respecto a qué pregunta" (quinta anotación); "saber cuándo un resumen es seguro" (§26).
- Estado: verificado (PDF leído).

#### Shannon, Claude E. (1949). "Communication in the Presence of Noise".
- Datos: *Proceedings of the IRE* 37(1) (ene 1949): 10–21, DOI 10.1109/jrproc.1949.232969 (Crossref). Reimpreso como "Classic Paper" en *Proceedings of the IEEE* 86(2) (feb 1998): 447–457, DOI 10.1109/jproc.1998.659497. Copia leída: https://web.cs.miami.edu/home/burt/learning/Csc524.092/docs/shannonpaper.pdf (la reimpresión de 1998).
- Qué dice: Teorema 1: una función sin frecuencias por encima de W "is completely determined by giving its ordinates at a series of points spaced 1/2W seconds apart". En el texto extraído se perdió la W; la fórmula exacta no se pudo leer.
- Dónde surgió: hiperesfera-investigacion.md, §25e (Dan, punto 8.2).
- Para qué en el MGT: "cuántas vistas hacen falta: al doble de la frecuencia (Shannon)".
- Estado: verificado (reimpresión de 1998 leída; datos de 1949 y 1998 en Crossref).

#### Candès, Emmanuel J.; Romberg, Justin; Tao, Terence (2006). "Robust uncertainty principles: exact signal reconstruction from highly incomplete frequency information".
- Datos: *IEEE Transactions on Information Theory* 52(2) (feb 2006): 489–509, DOI 10.1109/tit.2005.862083 (Crossref). arXiv:math/0409186, enviado el 10 sep 2004: https://arxiv.org/abs/math/0409186
- Qué dice: "f can be reconstructed exactly as the solution to the ℓ1 minimization problem": una señal con pocos elementos distintos de cero se recupera exacta desde pocas frecuencias.
- Dónde surgió: hiperesfera-investigacion.md, §25e (Dan, punto 8.2).
- Para qué en el MGT: "o pocas si es escasa": la condición de escasez permite recuperar con pocas vistas.
- Estado: verificado (resumen de arXiv y ficha de Crossref leídos).

#### Donoho, David L. (2006). "Compressed Sensing".
- Datos: *IEEE Transactions on Information Theory* 52(4) (abr 2006): 1289–1306, DOI 10.1109/TIT.2006.871582 (impresos en el PDF). Copia leída: https://people.ece.ubc.ca/janm/Papers_RG/Donoho_IT_April06.pdf
- Qué dice: el resumen empieza "Suppose [x] is an unknown vector in [ℝᵐ] (a digital image or signal); we plan to measure general linear functionals", y sigue "If [x] is known to be compressible by transform coding with a known transform…". Los símbolos se perdieron en la extracción; los corchetes son míos.
- Dónde surgió: hiperesfera-investigacion.md, §25e (Dan, punto 8.2).
- Para qué en el MGT: igual que Candès, Romberg y Tao: pocas mediciones bastan si la señal es comprimible.
- Estado: verificado (PDF leído).

#### Baez, John C.; Fritz, Tobias (2014). "A Bayesian characterization of relative entropy".
- Datos: *Theory and Applications of Categories* 29(16) (2014): 421–456, publicado el 12 ago 2014: https://www.maths.tcd.ie/EMIS/journals/TAC/volumes/29/16/29-16abs.html (resumen en el espejo EMIS que da el archivo).
- Qué dice: los morfismos de FinStat llevan "a stochastic right inverse s: Y → X", y "s provides a hypothesis about the state of the measured system given the result of a measurement". Cada medición va con una hipótesis de vuelta: lo que el sistema era, dado lo que se midió.
- Dónde surgió: hiperesfera-investigacion.md, §25, "¿Alguien lo unificó?" (Dan, punto 8.2).
- Para qué en el MGT: "una pérdida emparejada con su camino de vuelta"; caso de inversión bayesiana dentro de la adjunción (lectura del archivo).
- Estado: verificado (resumen leído). Sin DOI en la página.

#### Wikipedia. *Information content* (autoinformación, sorpresa).
- Datos: https://en.wikipedia.org/wiki/Information_content . El artículo atribuye el término "surprisal" a Edward W. Samson (informe de 1951) y cita a Tribus (1961).
- Qué dice: "the information content is defined as the negative log probability"; un suceso seguro: "Its occurrence is perfectly unsurprising and reveals no new information"; uno imposible "would be infinitely surprising"; "The information content of two independent events is the sum of each event's information content."
- Dónde surgió: hiperesfera-investigacion.md, §27, "El puente −log" (Dan, punto 15).
- Para qué en el MGT: el puente −log entre [0, 1] y [0, ∞]: lo seguro va a 0, lo imposible a ∞, y multiplicar se vuelve sumar.
- Estado: verificado en fuente secundaria (Wikipedia).

#### Wikipedia. *Odds* y *Logit*.
- Datos: https://en.wikipedia.org/wiki/Odds ; https://en.wikipedia.org/wiki/Logit . "Logit" atribuye el nombre a Joseph Berkson (1944) y "log-odds" a G. A. Barnard (1949).
- Qué dice:
  - Odds: "the ratio of the probability that the event will happen to the probability that the event will not happen"; "X to Y in favor" equivale a p = X/(X + Y). El ejemplo "3 a 1 es 75 %" no está en la página; sale de esa fórmula.
  - Logit: "the logit (logistic unit) or log-odds function is the quantile function associated with the standard logistic distribution"; "the logit is the inverse of the standard logistic function". El intervalo (0, 1) → (−∞, ∞) se perdió en la extracción.
- Dónde surgió: hiperesfera-investigacion.md, §27, tabla "Familias y puentes" (Dan, punto 15).
- Para qué en el MGT: puentes sin pérdida entre familias de magnitud; los momios mandan lo seguro a ∞ y −log lo manda a 0.
- Estado: verificado en fuente secundaria (Wikipedia).

---

### 21. Computación: vistas, lentes e interpretación abstracta

#### Nakano, Keisuke (2019). "Towards a Complete Picture of Lens Laws".
- Datos: arXiv:1910.10421, enviado el 23 oct 2019: https://arxiv.org/abs/1910.10421 ; versión HTML leída: https://ar5iv.arxiv.org/html/1910.10421 . La versión HTML trae un pie de congreso de plantilla ("Woodstock '18"), no fiable. Sin revista confirmada.
- Qué dice: *get* "generates a view from a given source data typically by extracting a part of the source"; *put* "reflects an update on the view with assist of the original source". Bajar a una vista pierde; subir de vuelta necesita el original.
- Dónde surgió: hiperesfera-investigacion.md, §25, "¿Alguien lo unificó?" (Dan, punto 8.2).
- Para qué en el MGT: recuperación "por complemento": la vista sola no basta, la vista más lo que quedó fuera sí.
- Estado: verificado (resumen de arXiv y texto HTML leídos).

#### Bancilhon, F.; Spyratos, N. (1981). "Update Semantics of Relational Views".
- Datos: *ACM Transactions on Database Systems* 6(4) (dic 1981): 557–575, DOI 10.1145/319628.319634 (Crossref). Copia leída: https://cs.uwaterloo.ca/~david/cs848/background/constant-complement.pdf
- Qué dice: "the database could be computed from the view and its complement" (fragmento). La base completa se reconstruye con la vista y su complemento.
- Dónde surgió: hiperesfera-investigacion.md, §25, "¿Alguien lo unificó?" (Dan, punto 8.2).
- Para qué en el MGT: recuperación exacta por complemento (segunda anotación).
- Estado: verificado (artículo leído en copia; ficha de Crossref).

#### Cousot, Patrick; Cousot, Radhia (1977). "Abstract interpretation: a unified lattice model for static analysis of programs by construction or approximation of fixpoints".
- Datos: *Proceedings of the 4th ACM SIGACT-SIGPLAN Symposium on Principles of Programming Languages (POPL '77)*, Los Ángeles, 17–19 ene 1977, pp. 238–252, DOI 10.1145/512950.512973 (Crossref). Ficha leída: https://cs.nyu.edu/~pmc309/COUSOTpapers/POPL77.shtml
- Qué dice (ficha): "The abstraction process is defined in section 6." La ficha no menciona conexiones de Galois.
- Dónde surgió: hiperesfera-investigacion.md, §25, "¿Alguien lo unificó?" (Dan, punto 8.2).
- Para qué en el MGT: abstracción y concreción como par de ida y vuelta (caso de adjunción, según el archivo).
- Estado: verificado (ficha y Crossref leídos). El artículo no se abrió; la fórmula de Galois que el archivo pone junto a esta cita no está en la ficha.

#### Blanchet, Bruno (2002). "Introduction to Abstract Interpretation" (notas).
- Datos: fechadas el 29 nov 2002 (ENS París y Max-Planck-Institut für Informatik); alojadas en la página del curso de M. Sagiv (Tel Aviv): https://www.cs.tau.ac.il/~msagiv/courses/asv/absint-1.pdf
- Qué dice: Definición 4: "(α, γ) is a Galois connection (or pair of adjoined functions) between L1 and L2 if and only if α ∈ L1 → L2, γ ∈ L2 → L1 and ∀x ∈ L1, ∀y ∈ L2, α(x) ≤2 y ⇔ x ≤1 γ(y)."
- Dónde surgió: hiperesfera-investigacion.md, §25, "¿Alguien lo unificó?" (Dan, punto 8.2).
- Para qué en el MGT: es la fuente real de "α(x) ≤ y ⇔ x ≤ γ(y)" que el archivo cita.
- Estado: verificado (PDF leído). El archivo la da como URL sin autor.

---

### 22. Fractales y dinámica compleja

#### Sierpiński, Wacław (1915). "Sur une courbe dont tout point est un point de ramification".
- Datos: *Comptes rendus hebdomadaires des séances de l'Académie des sciences* (París) 160 (1915): 302–305, según Wikipedia "Sierpiński triangle" (https://en.wikipedia.org/wiki/Sierpi%C5%84ski_triangle ). MaRDI confirma título, autor, revista y año, con JFM 45.0628.02 y enlace a Gallica en la página f302, sin volumen ni páginas: https://portal.mardi4nfdi.de/wiki/Publication:1473566
- Qué dice (Wikipedia): "Wacław Sierpiński described the Sierpiński triangle in 1915"; la figura agrandada "can be exactly partitioned into 3 scaled copies of itself" (la razón de escala se perdió en la extracción); el triángulo de Pascal coloreado por paridad tiende al de Sierpiński.
- Dónde surgió: hiperesfera-investigacion.md, §28, "Sierpinski" (Dan, nota final).
- Para qué en el MGT: una regla binaria (par o impar) repetida da una forma de dimensión intermedia; corresponde con la magnitud binaria y la paridad de vueltas. Riesgo que marca el archivo: la dimensión fraccionaria mide rugosidad, no un lugar entre dimensiones.
- Estado: verificado en fuente secundaria (Wikipedia; MaRDI para título, revista y año). El artículo no se abrió.

#### Weisstein, Eric W. "Sierpiński Sieve", *MathWorld*.
- Datos: https://mathworld.wolfram.com/SierpinskiSieve.html
- Qué dice: "The capacity dimension is therefore" d = log₂3 = ln 3/ln 2 = 1,584962500…; "The Sierpinski sieve is given by Pascal's triangle (mod 2)".
- Dónde surgió: hiperesfera-investigacion.md, §28, "Sierpinski" (Dan, nota final).
- Para qué en el MGT: la razón medible que pide el archivo ("una razón o una dimensión") para que la correspondencia no sea maroma.
- Estado: verificado en fuente secundaria (MathWorld). MathWorld la llama dimensión de capacidad, no de Hausdorff.

#### Wikipedia. *Lucas's theorem*.
- Datos: https://en.wikipedia.org/wiki/Lucas%27s_theorem . Según el artículo: Édouard Lucas (1878), "Théorie des Fonctions Numériques Simplement Périodiques", *American Journal of Mathematics* 1(2): 184–196; 1(3): 197–240; 1(4): 289–321 (no abierto).
- Qué dice: "For non-negative integers m and n and a prime p, the following congruence relation holds" (la fórmula se perdió): el binomial módulo p es el producto de binomiales de los dígitos en base p. El binomial es impar exactamente cuando los unos de n en binario están entre los unos de m; eso da "a peculiar distribution of odd numbers in Pascal's triangle", parecida al triángulo de Sierpiński.
- Dónde surgió: hiperesfera-investigacion.md, §28, "Sierpinski" (Dan, nota final).
- Para qué en el MGT: dice cuándo un número de Pascal es impar (fila 4: 1 4 6 4 1).
- Estado: verificado en fuente secundaria (Wikipedia).

#### Wikipedia. *Rule 90*.
- Datos: https://en.wikipedia.org/wiki/Rule_90 . El nombre viene de la notación de Wolfram (1983), "Statistical mechanics of cellular automata", *Reviews of Modern Physics* 55(3): 601–644; también Martin, Odlyzko y Wolfram (1984) (según el artículo; no abiertos).
- Qué dice: "In the case of Rule 90, each cell's new value is the exclusive or of the two neighboring values"; "This is a discrete version of the Sierpiński triangle."
- Dónde surgió: hiperesfera-investigacion.md, §28, "Sierpinski" (Dan, nota final).
- Para qué en el MGT: la regla binaria (XOR) que produce la forma anidada exacta.
- Estado: verificado en fuente secundaria (Wikipedia).

#### Wikipedia. *Chaos game*.
- Datos: https://en.wikipedia.org/wiki/Chaos_game . Cita a Barnsley, *Fractals Everywhere* (1993), doi 10.1016/C2013-0-10335-2, sin atribuirle el nombre.
- Qué dice: "Using a regular triangle and the factor 1/2 will result in the Sierpinski triangle".
- Dónde surgió: hiperesfera-investigacion.md, §28, "Sierpinski" (Dan, nota final).
- Para qué en el MGT: tercera vía (azar) a la misma forma: paridad, XOR y caos dan el mismo Sierpiński.
- Estado: verificado en fuente secundaria (Wikipedia). Quién acuñó "chaos game" no está confirmado.

#### Mandelbrot, Benoit B. (1980). "Fractal Aspects of the Iteration of z → λz(1 − z) for Complex λ and z".
- Datos: *Annals of the New York Academy of Sciences* 357 (1980): 249–259 (impreso en la copia), DOI 10.1111/j.1749-6632.1980.tb29690.x (según Wikipedia "Mandelbrot set"). Copia leída: https://people.ucsc.edu/~rmont/classes/chao/2013/Orig_Papers/Mandelbrot.pdf
- Qué dice: empieza "Given a mapping z - f(z, A), where f is a rational function of both z and A," (así sale del OCR; la flecha y la λ son errores de lectura). Estudia λz(1 − z), no z² + c.
- Dónde surgió: hiperesfera-investigacion.md, §28, "Mandelbrot" (Dan, nota final).
- Para qué en el MGT: origen del conjunto que el archivo lee como "0 e ∞ con dirección, y la dirección vive en la frontera".
- Estado: verificado (copia del artículo leída; DOI en fuente secundaria).

#### Wikipedia. *Mandelbrot set*.
- Datos: https://en.wikipedia.org/wiki/Mandelbrot_set
- Qué dice: el conjunto de los c para los que la sucesión "remains bounded in absolute value" (fórmula perdida en la extracción); "Douady and Hubbard showed that the Mandelbrot set is connected"; "The Hausdorff dimension of the boundary of the Mandelbrot set equals 2".
- Dónde surgió: hiperesfera-investigacion.md, §28, "Mandelbrot" (Dan, nota final).
- Para qué en el MGT: en z → z², 0 e ∞ atraen y la frontera es pura fase (lectura del archivo).
- Estado: verificado en fuente secundaria (Wikipedia).

#### Douady, Adrien; Hubbard, John H. (1982). "Itération des polynômes quadratiques complexes".
- Datos: *Comptes Rendus de l'Académie des Sciences, Paris, Série I, Mathématique* 294(3) (1982): 123–126, según la bibliografía de Kahn (2001), "The Mandelbrot Set is Connected: a Topological Proof": https://www.math.brown.edu/jk17/mconn.pdf (el archivo da esta dirección). Wikipedia la cita como "Comptes Rendus" sin volumen.
- Qué dice (Kahn): "Douady and Hubbard[1] showed that the Mandelbrot set is connected"; su prueba "was analytic in that it directly constructed the Riemann map from the complement of the Mandelbrot set to the complement of the disk."
- Dónde surgió: hiperesfera-investigacion.md, §28, "Mandelbrot" (Dan, nota final).
- Para qué en el MGT: el Mandelbrot es de una sola pieza.
- Estado: verificado en fuente secundaria (Kahn 2001, notas fechadas el 8 mar 2001). El artículo de 1982 no se abrió. El enlace del archivo es la prueba de Kahn, no el artículo de Douady y Hubbard.

#### Shishikura, Mitsuhiro (1998). "The Hausdorff dimension of the boundary of the Mandelbrot set and Julia sets".
- Datos: *Annals of Mathematics* 147(2) (1998): 225–267, DOI 10.2307/121009: https://annals.math.princeton.edu/articles/12909
- Qué dice: "It is shown that the boundary of the Mandelbrot set M has Hausdorff dimension two".
- Dónde surgió: hiperesfera-investigacion.md, §28, "Mandelbrot" (Dan, nota final).
- Para qué en el MGT: una dimensión medible del borde, del tipo que el archivo pide para que la correspondencia no sea maroma.
- Estado: verificado (ficha y resumen de Annals leídos).

#### Wikipedia. *Julia set*.
- Datos: https://en.wikipedia.org/wiki/Julia_set . Cita a Julia (1918), "Mémoire sur l'itération des fonctions rationnelles", y a Fatou (1917), "Sur les substitutions rationnelles" (no abiertos).
- Qué dice: para z → z², "the Julia set is the unit circle and on this the iteration is given by doubling of angles"; para polinomios, "∞ is a super-attracting fixed point".
- Dónde surgió: hiperesfera-investigacion.md, §28, "Mandelbrot" (Dan, nota final).
- Para qué en el MGT: girar y escalar a la vez; el círculo que separa 0 de ∞ es donde la fase se duplica.
- Estado: verificado en fuente secundaria (Wikipedia).

#### Hart, John C.; Sandin, Daniel J.; Kauffman, Louis H. (1989). "Ray Tracing Deterministic 3-D Fractals".
- Datos: *Computer Graphics* 23(3) (jul 1989; SIGGRAPH '89, Boston): 289–296 (impreso en el PDF): https://www.evl.uic.edu/hypercomplex/html/book/rtqjs.pdf . Confirmado en la ficha del EVL: https://www.evl.uic.edu/pubs/1511 . La ficha de SIGGRAPH History (https://history.siggraph.org/?p=119380) da solo título y autores. DOI no confirmado.
- Qué dice: los conjuntos de Julia, "as shown first in 1982 [14], they exist in the 4-D space of the quaternions as well." La referencia [14] es "Norton, V. A. Generation and rendering of geometric fractals in 3-D. Computer Graphics 16, 3 (1982), 61-67."
- Dónde surgió: hiperesfera-investigacion.md, §28, "Cuaterniones y 4D" (Dan, nota final).
- Para qué en el MGT: fractales en la hiperesfera; según el archivo, pasarlos a cuaterniones no añade por sí solo nada nuevo.
- Estado: verificado (PDF leído).

#### Norton, Alan (1982). "Generation and display of geometric fractals in 3-D".
- Datos: *ACM SIGGRAPH Computer Graphics* 16(3) (jul 1982): 61–67, DOI 10.1145/965145.801263; también en las actas de SIGGRAPH '82, DOI 10.1145/800064.801263 (Crossref).
- Qué dice: no leído.
- Dónde surgió: hiperesfera-investigacion.md, §28, "Cuaterniones y 4D", vía Hart, Sandin y Kauffman (Dan, nota final).
- Para qué en el MGT: primer trabajo con conjuntos de Julia en cuaterniones, según Hart y colegas.
- Estado: verificado en fuente secundaria (Crossref para los datos; Hart et al. 1989 para el contenido). Crossref da el título "Generation and display…" y el nombre Alan; Hart et al. y el archivo dicen "Generation and rendering…" y "V. A.".

#### Wikipedia. *Mandelbulb* (White y Nylander, 2009).
- Datos: https://en.wikipedia.org/wiki/Mandelbulb . Remite a las páginas de Daniel White (skytopia.com) y Paul Nylander (bugman123.com), no abiertas.
- Qué dice: "The Mandelbulb is a three-dimensional fractal developed in 2009 by Daniel White and Paul Nylander using spherical coordinates"; también: "It is possible to construct Mandelbrot sets in 4 dimensions using quaternions and bicomplex numbers."
- Dónde surgió: hiperesfera-investigacion.md, §28, "Cuaterniones y 4D" (Dan, nota final).
- Para qué en el MGT: muestra que la extensión 3D conocida usa coordenadas esféricas, no cuaterniones.
- Estado: verificado en fuente secundaria (Wikipedia).

#### Feigenbaum, Mitchell J. (1978). "Quantitative universality for a class of nonlinear transformations".
- Datos: *Journal of Statistical Physics* 19(1) (1978): 25–52, según Wikipedia "Feigenbaum constants" (https://en.wikipedia.org/wiki/Feigenbaum_constants ); DOI 10.1007/BF01020332 y zbMATH 0509.58037 según MaRDI (https://portal.mardi4nfdi.de/wiki/Publication:1838214 ), que no da volumen ni páginas.
- Qué dice (Wikipedia): δ = "4.6692..."; Feigenbaum "also showed it to hold for all one-dimensional maps with a single quadratic maximum".
- Dónde surgió: hiperesfera-investigacion.md, §28, "Qué significaría para el MGT" (Dan, nota final).
- Para qué en el MGT: anidamiento "casi igual" con una constante universal, frente al anidamiento exacto de Sierpiński.
- Estado: verificado en fuente secundaria (Wikipedia y MaRDI). El artículo no se abrió.

## 2. Física

### 1. Espinores, giro de 4π y neutrones

#### Rauch, H.; Zeilinger, A.; Badurek, G.; Wilfing, A.; Bauspiess, W.; Bonse, U. (1975). *Verification of coherent spinor rotation of fermions*.
- Datos: Physics Letters 54A (6), 425–427; recibido 15 ago 1975, publicado 20 oct 1975. PDF: https://www.oeaw.ac.at/fileadmin/Institute/IQOQI-Vienna/PDF/publications-zeilinger/1975_Verification_of_Coherent_Spinor_Rotation_of_Fermions.pdf (DOI no encontrado en las fuentes).
- Qué dice: interferometría de neutrones; el periodo medido de (144 ± 8) G·cm concuerda con los 149 G·cm previstos para un giro de 4π: "interference oscillations which are consistent with the predicted 4π-value". Un giro de 2π cambia el signo del espinor.
- Dónde surgió: hiperesfera-investigacion.md, §3 ("Medido con neutrones: Rauch y otros, Phys. Lett. 54A (1975)"); conversación 17 dic 04:16Z ("se ha medido con neutrones: hay que girar 720° para volver al inicio").
- Para qué en el MGT: respalda la "vuelta en 4D" de la hiperesfera (360° frente a 720°) y la pérdida de 1 bit al pasar de S³ a SO(3) (MGT.md, "De 4D a 3D se pierde información"; pista del espín).
- Estado: verificado (PDF del artículo en el sitio del IQOQI/ÖAW). El archivo lo daba sin estado explícito y sin título.

#### Werner, S. A.; Colella, R.; Overhauser, A. W.; Eagen, C. F. (1975). *Observation of the phase shift of a neutron due to precession in a magnetic field*.
- Datos: Physical Review Letters 35 (16), 1053–1055, 20 oct 1975. DOI 10.1103/PhysRevLett.35.1053. URL usada por el proyecto: https://faculty.cst.temple.edu/~tuf43817/PHYS5701/PhysRevLett.35.1053.pdf
- Qué dice: precesión del neutrón en un campo magnético dentro de un interferómetro; "The oscillation period is 62 ± 2 G", de acuerdo con la predicción para 4π "within the experimental errors".
- Dónde surgió: hiperesfera-investigacion.md, §3 ("Werner y otros, PRL 35, 1053 (1975)").
- Para qué en el MGT: igual que Rauch y otros: medición física de que un espinor necesita 720° para volver.
- Estado: verificado (PDF del artículo; metadatos en Scilit).

#### Penrose, R.; Rindler, W. (1984). *Spinors and Space-Time*.
- Datos: Cambridge University Press (Cambridge Monographs on Mathematical Physics), vol. 1, *Two-Spinor Calculus and Relativistic Fields*, 1984 (catálogo de MTSU). Los archivos no dicen qué volumen.
- Qué dice: según preguntas.md, en Hopf la antípoda es el mismo número; "el signo que separa es el del espinor".
- Dónde surgió: preguntas.md, Q21 (línea "Hopf (1931) mete la esfera de Riemann en S³…"); direccion.md ("Busqué en Baez, Hopf, Penrose y Rindler").
- Para qué en el MGT: el signo del espinor como la "cuarta dualidad" que Riemann no ve (Q21).
- Estado: solo mencionado (los archivos lo citan sin volumen ni página; la ficha del vol. 1 se comprobó en el catálogo de MTSU, 17 dic).

#### Mathews, D. V. (2023). *Spinors and horospheres*.
- Datos: Daniel V. Mathews, arXiv:2308.09233 (math.GT), v1 18 ago 2023, v2 3 mar 2025: https://arxiv.org/abs/2308.09233v2
- Qué dice: correspondencia biyectiva entre espinores no nulos y horoesferas con decoración de espín en ℍ³ (Teorema 1). La aplicación a banderas, Φ₁, es 2 a 1: "Φ₁ is smooth, surjective and 2–1", así que κ y −κ dan la misma bandera. La frase "φ₁(κ) = φ₁(κ′) iff κ = e^{iθ}κ′" es de otra aplicación, φ₁(κ) = κκ* (a las matrices hermíticas, con imagen en el cono de luz), cuyas fibras son círculos de fase. En el recubrimiento doble, "rotating the flag through 2π is no longer a loop, but rotating the flag through 4π gives a loop". La frase "κ y −κ dan la misma bandera y difieren en un giro de 2π" es nuestra lectura, no una cita.
- Dónde surgió: preguntas.md, Q21.
- Para qué en el MGT: mismo uso que Penrose y Rindler (signo del espinor). Es de frontera con la matemática; se incluye solo por el uso del espinor.
- Estado: verificado (arXiv, ficha y texto, 17 dic). La frase del proyecto es paráfrasis.

#### Espín del electrón y 720° (sin autor).
- Datos: —
- Qué dice: "La representación en la hiperesfera necesita dos vueltas para volver, como el espín del electrón." Respuesta en la conversación: "es matemática conocida, la de los espinores. La usa la física para el espín del electrón, que necesita 720° para volver a como estaba" (17 dic 00:36Z). Dan pidió guardarlo "como hipótesis para cuando lleguemos a unidades de medida y otras formas físicas". El 17 dic 01:59Z se explicó con un cinturón (truco del cinturón de Dirac, sin nombrar a Dirac).
- Dónde surgió: MGT.md, "Espín (16 dic, 7:05 PM; pista, no hallazgo)"; conversación del canal, 17 dic 00:36Z, 01:05Z aprox. y 01:59Z.
- Para qué en el MGT: pista física de la hiperesfera; retomarla con formas físicas.
- Estado: solo mencionado (conocimiento estándar; sin fuente; respaldado por Rauch y Werner, arriba).

---

### 2. Fase geométrica (Berry) y esfera de Bloch

#### Berry, M. V. (1984). *Quantal phase factors accompanying adiabatic changes*.
- Datos: Proceedings of the Royal Society of London A 392 (1802), 45–57, 8 mar 1984. DOI 10.1098/rspa.1984.0023. Ficha: https://api.crossref.org/works/10.1098/rspa.1984.0023
- Qué dice: "A quantal system in an eigenstate, slowly transported round a circuit C… will acquire a geometrical phase factor exp{iγ(C)} in addition to the familiar dynamical phase factor"; "γ(C) is calculated for spinning particles in slowly-changing magnetic fields". Para espín ½ la fase es −Ω/2 (Ω = ángulo sólido); el archivo aclara que ese resultado está en el cuerpo, que no pudo leer.
- Dónde surgió: hiperesfera-investigacion.md, §3 y §12; notas de trabajo del hilo de investigación (17 dic: "Berry resumen vía Crossref").
- Para qué en el MGT: lo que la hiperesfera ve y Riemann no (la fase) es real y se mide en un recorrido cerrado; caso limpio de pérdida de información entre dimensiones con camino de recuperación (guardar la fase, medir el recorrido).
- Estado: verificado (el archivo lo verificó en el resumen del autor vía Crossref; el cuerpo no se leyó porque la Royal Society y la copia de Berry rechazaron la descarga, 403). Confirmé los datos bibliográficos en Crossref.

#### Filipp, S.; Klepp, J.; Hasegawa, Y.; Plonka-Spehr, C.; Schmidt, U.; Geltenbort, P.; Rauch, H. (2009). *Experimental demonstration of the stability of Berry's phase for a spin-1/2 particle*.
- Datos: arXiv 0812.3757; DOI 10.1103/PhysRevLett.102.030404 (Phys. Rev. Lett. 102, 030404). URL del proyecto: https://arxiv.org/pdf/0812.3757
- Qué dice: neutrones ultrafríos atrapados en un campo magnético que varía cíclicamente; estabilidad de la fase de Berry.
- Dónde surgió: hiperesfera-investigacion.md, §3, junto con la frase "con neutrones se midió −0,51(1)·Ω".
- Para qué en el MGT: medición de la fase geométrica para espín ½ con neutrones.
- Estado: verificado (página de arXiv) en autores y DOI. El valor −0,51(1)·Ω no aparece en el resumen; no verifiqué en qué texto está.

#### Cohen, E.; Larocque, H.; Bouchard, F.; Nejadsattari, F.; Gefen, Y.; Karimi, E. (2019). *Geometric phase from Aharonov–Bohm to Pancharatnam–Berry and beyond*.
- Datos: arXiv 1912.12596; DOI 10.1038/s42254-019-0071-1 (Nature Reviews Physics). URL del proyecto: https://arxiv.org/pdf/1912.12596
- Qué dice: revisión de la fase geométrica.
- Dónde surgió: hiperesfera-investigacion.md, §3 (fuente de la fase −Ω/2 y del valor medido).
- Para qué en el MGT: igual que Berry.
- Estado: verificado (página de arXiv). El archivo no daba título ni autores.

#### Esfera de Bloch (sin autor; uso físico del qubit).
- Datos: sin fuente concreta en los archivos.
- Qué dice: "los estados de un qubit son S³; la esfera de Bloch es S³ sin la fase global, que no se puede medir" (hiperesfera-investigacion.md §3); "la esfera con la que se dibuja un qubit (la de Bloch) no ve la fase global" (conversación del canal, 17 dic 04:11Z); "Los estados de un qubit viven en S³, que es nuestra Hiperesfera" (17 dic 04:36Z).
- Dónde surgió: hiperesfera-investigacion.md §3 y §10; conversación del canal, 17 dic.
- Para qué en el MGT: la pérdida S³ → S² (un ángulo) es la misma en Hopf, Riemann y Bloch; tabla "Dos pérdidas distintas".
- Estado: solo mencionado (conocimiento estándar; sin fuente concreta en los archivos, que la marcaban "verificado" sin URL).

---

### 3. Electromagnetismo: Maxwell, nudos de luz, monopolos y hopfiones

#### Maxwell, J. C. (1861–1865). *On Physical Lines of Force* (1861–1862) y *A Dynamical Theory of the Electromagnetic Field* (1865).
- Datos: las fuentes no dan revista. "On Physical Lines of Force" salió en cuatro partes en el *Philosophical Magazine* (1861–1862) y ahí se introduce la corriente de desplazamiento; "A Dynamical Theory…" es de 1865 (Wikipedia, "On Physical Lines of Force"). El número de volumen que da Wikipedia (90) parece de una reimpresión; no lo tomo como dato.
- Qué dice: "La ley de Ampère no conservaba la carga con campos que cambian"; forma recuperada: "Un término nuevo que completa la ecuación y predice ondas (PR-1, PR-8)". En la conversación: "a las ecuaciones de Maxwell les faltaba un término, y al agregarlo se unieron la electricidad, el magnetismo y la luz" (15 dic 22:12Z).
- Dónde surgió: consideraciones.md, "Casos históricos candidatos…" y PR-8; FO-02 ("Maxwell, S1-15"); FF-01; pruebas/candidatos.md ("Electricidad y magnetismo… Maxwell (décadas de 1860 y 1870)", propuesta del canal, 16 dic, marcada "fechas… sin verificar"); v0.5 (Einstein 1905: "la transformación de Galileo no conserva la forma de las ecuaciones de Maxwell"); inventario.md P14 y P18.
- Para qué en el MGT: caso de "descubrir la forma que falta" (IN-01, PR-8); unificación (FO-02); candidato de prueba "descubrir como si no se hubiera descubierto".
- Estado: verificado en fuente secundaria (Wikipedia, "On Physical Lines of Force": 1861, corriente de desplazamiento en ese artículo, ondas en 1865). candidatos.md lo marca sin verificar.

#### Rañada, A. F. (1989). *A topological theory of the electromagnetic field*.
- Datos: Letters in Mathematical Physics 18 (2), 97–106. DOI 10.1007/BF00401864.
- Qué dice: soluciones del electromagnetismo construidas con la fibración de Hopf (luz anudada).
- Dónde surgió: hiperesfera-investigacion.md, §6 ("Luz anudada: Rañada (1989)"); conversación del canal, 17 dic 03:44Z ("hay quienes construyen campos electromagnéticos a partir de la misma fibración de Hopf, la de los nudos de luz").
- Para qué en el MGT: vínculo físico real entre Hopf y campos electromagnéticos, a raíz de la pregunta de Dan sobre el campo terrestre.
- Estado: verificado (repositorio de la Universidad Complutense, produccioncientifica.ucm.es). El archivo solo daba autor y año.

#### Kedia, H.; Bialynicki-Birula, I.; Peralta-Salas, D.; Irvine, W. T. M. (2013). *Tying knots in light fields*.
- Datos: arXiv 1302.0342; DOI 10.1103/PhysRevLett.111.150404 (Phys. Rev. Lett. 111, 150404). URL del proyecto: https://arxiv.org/pdf/1302.0342
- Qué dice: familia de soluciones nulas de Maxwell en el vacío "whose field lines encode all torus knots and links". El archivo lo resume como "soluciones de Maxwell cuyas líneas son fibras de Hopf".
- Dónde surgió: hiperesfera-investigacion.md, §6.
- Para qué en el MGT: igual que Rañada.
- Estado: verificado (arXiv). Matiz: el resumen no nombra la fibración de Hopf; la parte "fibras de Hopf" es la lectura del archivo (la solución de Hopf–Rañada es el caso base de esa familia).

#### Ryder, L. H. (1980). *Dirac monopoles and the Hopf map S³ to S²*.
- Datos: Journal of Physics A: Mathematical and General 13 (2), 437–447, 1 feb 1980. DOI 10.1088/0305-4470/13/2/012.
- Qué dice: "El monopolo magnético de Dirac es la fibración de Hopf"; "Es el vínculo real más fuerte, pero la Tierra no tiene monopolo."
- Dónde surgió: hiperesfera-investigacion.md, §6.
- Para qué en el MGT: muestra qué parte de la física sí es Hopf.
- Estado: verificado (Scilit).

#### Dirac, P. A. M. (1931). *Quantised singularities in the electromagnetic field*.
- Datos: *Proceedings of the Royal Society A* 133 (821): 60–72, sept 1931; recibido el 28 may 1931; DOI 10.1098/rspa.1931.0130 (Wikipedia, "Dirac string"); escaneo: https://wucj.lab.westlake.edu.cn/teach/CNYang/Lec7_dirac1931.pdf
- Qué dice: el monopolo magnético (vía Ryder 1980). En el artículo, la existencia de un polo magnético "requires a quantisation of electric charge": la carga de una partícula en su campo "must have for its charge some integral multiple (positive or negative) of e".
- Dónde surgió: hiperesfera-investigacion.md §6 (implícito); notas de trabajo del hilo de investigación: "Sin abrir originales: … Dirac 1931".
- Para qué en el MGT: igual que Ryder.
- Estado: verificado (ficha en Wikipedia y en la Royal Society; texto escaneado leído, 17 dic).

#### Kent, N. y otros (2021). *Creation and observation of Hopfions in magnetic multilayer systems*.
- Datos: Nature Communications 12, 1562 (10 mar 2021). DOI 10.1038/s41467-021-21846-5. Autores: Kent, Reynolds, Raftrey, Campbell, Virasawmy, Dhuey, Chopdekar, Hierro-Rodriguez, Sorrentino, Pereiro, Ferrer, Hellman, Sutcliffe, Fischer.
- Qué dice: hopfiones magnéticos observados en materiales; "ahí lo anudado son los espines, no las líneas del campo".
- Dónde surgió: hiperesfera-investigacion.md, §6.
- Para qué en el MGT: pieza real que acerca la idea de Dan sin respaldarla.
- Estado: verificado (PubMed Central). El archivo solo daba "Kent y otros, Nat. Commun. 2021".

#### Arnold, Vladimir I. (1974; trad. inglesa 1986). "The asymptotic Hopf invariant and its applications".
- Datos:
  - Original en *Proc. All-Union School in Differential Equations with Infinite Number of Variables and in Dynamical Systems with Infinite Number of Degrees of Freedom*, Dilizhan, 1973, pp. 229–256, Academia de Ciencias de la RSS de Armenia, 1974. La portada escaneada pone "Dilhan" por errata.
  - Traducción inglesa en *Selecta Mathematica Sovietica* 5(4) (1986): 327–345, Birkhäuser Boston. No dice quién tradujo.
  - Reimpreso en *Vladimir I. Arnold – Collected Works*, vol. 2, Springer, 2014, DOI 10.1007/978-3-642-31031-7_32.
  - Fuentes: https://link.springer.com/chapter/10.1007/978-3-642-31031-7_32 ; https://webhomes.maths.ed.ac.uk/~v1ranick/papers/arnold19.pdf (solo la portada).
- Qué dice (resumen de Springer):
  - El invariante de Hopf clásico "is equal to the linking number of the two curves that are the preimages of any two regular points of the two-sphere".
  - "The asymptotic Hopf invariant is an invariant of a divergence-free vector field on a three-dimensional manifold with given volume element."
  - "It is invariant under the group of volume-preserving diffeomorphisms, and describes the ″helicity″ of the field, i.e., the mean asymptotic rotation of the phase curves around each other."
  - "In the general case the asymptotic Hopf invariant can have any real value (whereas the classical Hopf invariant is always an integer)."
- Dónde surgió: hiperesfera-investigacion.md, §20 ("Núcleo terrestre: helicidad y Hopf", Dan, punto 23), que ya lo citaba; conversación del canal, 17 dic, 05:28 (respuesta del agente, punto 23); Dan pidió guardarla, 17 dic, 06:22.
- Para qué en el MGT:
  - Mide cuánto se enlazan, en promedio, las líneas de un campo, como aros. Es la versión continua del enlace de Hopf.
  - Pasa de un entero (Hopf clásico) a cualquier número real: otra vez del discreto a la magnitud.
  - Base para la hipótesis del núcleo terrestre con helicidad (Física §4).
- Estado: verificado (resumen y ficha de Springer; portada del escaneo de Ranicki). No leí el cuerpo. Que el original esté en ruso es inferencia (Selecta Mathematica Sovietica publica traducciones del ruso); ninguna página leída lo dice.

#### Moffatt, H. K. (1969). "The degree of knottedness of tangled vortex lines".
- Datos: *Journal of Fluid Mechanics* 35(1): 117–129, DOI 10.1017/S0022112069000991. Ficha y resumen: https://scispace.com/papers/the-degree-of-knottedness-of-tangled-vortex-lines-3fp8h6ynqa
- Qué dice: para dos filamentos de vorticidad, la integral "is equal to αK1K2 where α is an integer representing the degree of linkage of the two filaments" ("α = 0 if they are unlinked, ± 1 if they are singly linked"); es invariante y se interpreta como "the conservation of linkages of vortex lines". Discute dos invariantes magnetohidrodinámicos de Woltjer (1958).
- Dónde surgió: hiperesfera-investigacion.md, §20 (la helicidad como medida de enlace, vía Wikipedia) y §24 (tabla de fuentes: "Muro de pago"); fuentes-pendientes.md. Es la fuente física que Arnold generaliza.
- Para qué en el MGT: es el caso físico (fluidos y campos magnéticos) de lo que Arnold hace en matemática.
- Estado: verificado en fuente secundaria (ficha y resumen en SciSpace). No abrí el artículo en Cambridge.

---

### 4. Campo magnético de la Tierra

#### Pregunta de Dan: el campo terrestre como esfera 4D desdoblada en 3D (sin autor).
- Datos: —
- Qué dice: Dan: "Esa forma rara podría ser porque en 3D se desdobla el campo magnético, pero en 4D sería algo como lo que estamos haciendo?" (17 dic 03:42Z); "Nadie antes ha pensado que el campo magnético de la tierra podría ser una o más esfera(s) en 4D proyectada(s) en 3D? Investiga bien" (17 dic 04:35Z).
- Dónde surgió: MGT.md, "Campo magnético (16 dic, 9:42 PM; pista, no hallazgo)"; hiperesfera-investigacion.md §6 y §9.
- Para qué en el MGT: hipótesis abierta (núcleo toroidal con helicidad), "que nadie ha publicado".
- Estado: hipótesis de Dan, no es una referencia.

#### NOAA, NCEI. *Geomagnetism Frequently Asked Questions*.
- Datos: https://www.ncei.noaa.gov/products/geomagnetism-frequently-asked-questions
- Qué dice: más del 90 % del campo es el campo principal de la geodinamo, aproximado por un dipolo inclinado unos 10°.
- Dónde surgió: hiperesfera-investigacion.md, §6 y §9.
- Para qué en el MGT: por fuera el campo es casi un dipolo; las líneas del dipolo no se enlazan (helicidad cero), así que no es la imagen de una fibración de Hopf.
- Estado: verificado (el archivo lo marca así, con la URL de NOAA).

#### Recursos Naturales Canadá (NRCan). [página sobre el campo magnético terrestre].
- Datos: https://geomag.nrcan.gc.ca/mag_fld/fld2-en.php
- Qué dice: "In the Earth, toroidal fields are confined to the core and are not detectible at the Earth's surface".
- Dónde surgió: hiperesfera-investigacion.md, §9.
- Para qué en el MGT: por dentro el campo no es un dipolo; base de la hipótesis abierta sobre el núcleo.
- Estado: verificado (el archivo, con la URL).

#### Glatzmaier, G. A.; Roberts, P. H. (sin año en las fuentes). [simulación de la geodinamo].
- Datos: no se dan.
- Qué dice: el campo es dipolar fuera "but much more complicated in the core".
- Dónde surgió: hiperesfera-investigacion.md, §9 (citado a través de las páginas de NRCan o de Shebalin).
- Para qué en el MGT: igual que NRCan.
- Estado: verificado en fuente secundaria (según el archivo, dentro de las fuentes citadas; no se abrió la simulación original).

#### Shebalin, J. V. (2021). *Magnetic Helicity and the Geodynamo*.
- Datos: Fluids 6 (3), 99 (marzo de 2021). DOI 10.3390/fluids6030099. URL del proyecto: https://www.mdpi.com/2311-5521/6/3/99
- Qué dice: "without magnetic helicity there is no dipole field".
- Dónde surgió: hiperesfera-investigacion.md, §9.
- Para qué en el MGT: dentro del núcleo hay helicidad (líneas que se enlazan), que es lo que define a Hopf; base de la hipótesis abierta.
- Estado: verificado (DOAJ). El archivo no daba el título.

#### Kaluza–Klein; Sorkin; Gross, D. J. y Perry, M. J. (1983). [monopolo de Kaluza–Klein].
- Datos: nLab, "Kaluza-Klein monopole": https://ncatlab.org/nlab/show/Kaluza-Klein+monopole
- Qué dice: en Kaluza–Klein el electromagnetismo es "a gauge theory on a fiber bundle, the circle bundle, with gauge group U(1)"; el monopolo tiene, fuera del centro, "a multiple of the complex Hopf fibration".
- Dónde surgió: hiperesfera-investigacion.md, §9.
- Para qué en el MGT: el dipolo leído como geometría de una dimensión más.
- Estado: verificado en fuente secundaria (nLab, según el archivo). Sorkin y Gross–Perry: solo citados vía nLab, sin obra abierta.

#### Kaluza, Theodor (1921). *Zum Unitätsproblem der Physik*.
- Datos: *Sitzungsberichte der Preußischen Akademie der Wissenschaften (Berlin), Mathematisch-Physikalische Klasse*, 1921, pp. 966–972 (sesión del 22 dic 1921, presentado por Einstein). Traducción inglesa revisada de V. T. Toth (basada en T. Muta), con la paginación original: https://grid.vttoth.com/DOCUMENTS/Kaluza-1921.pdf ; también arXiv:1803.08616.
- Qué dice: propone "a new fifth dimension of the world" para unir gravitación y electromagnetismo: el potencial electromagnético entra en la métrica de cinco dimensiones (g₀κ = 2αqκ), y los símbolos de Christoffel con índice 0 dan el campo, Γ₀κλ = αF^κλ; las magnitudes no dependen de la quinta coordenada (condición cilíndrica, p. 967).
- Dónde surgió: informe de la hiperesfera (correspondencias/matematica/hiperesfera-investigacion.md, dipolo como geometría de una dimensión más), 17 dic.
- Para qué en el MGT: precedente de que un campo (el electromagnético) puede leerse como geometría de una dimensión más; relevante para la hipótesis de Dan sobre el campo terrestre y la gravedad como curvatura de la forma del universo.
- Estado: verificado (traducción con paginación original y ficha en Wikipedia, 17 dic). No leí el alemán.

#### Klein, Oskar (1926). *Quantentheorie und fünfdimensionale Relativitätstheorie*.
- Datos: *Zeitschrift für Physik* 37: 895–906; recibido el 28 abr 1926; DOI 10.1007/BF01397481. Escaneo del original: https://www.zarm.uni-bremen.de/2forschung/gravi/laemmerzahl/hdg2008/sources/Klein_ZPhysik26.pdf
- Qué dice: une la teoría de Kaluza „für den Zusammenhang zwischen Elektromagnetismus und Gravitation" con la mecánica ondulatoria de de Broglie y Schrödinger; toma soluciones en las que „die fünfte Dimension rein harmonisch auftritt, mit einer bestimmten mit der Planckschen Konstante zusammenhängenden Periode": la quinta dimensión es periódica (un círculo).
- Dónde surgió: informe de la hiperesfera (correspondencias/matematica/hiperesfera-investigacion.md, dipolo como geometría de una dimensión más), 17 dic.
- Para qué en el MGT: precedente de que un campo (el electromagnético) puede leerse como geometría de una dimensión más; relevante para la hipótesis de Dan sobre el campo terrestre y la gravedad como curvatura de la forma del universo.
- Estado: verificado (escaneo del original en alemán y DOI en MaRDI, 17 dic).

#### Farahani, A.; Riazi, N. (2019). *Dipole and String Solutions of the Kaluza–Klein Theory*.
- Datos: arXiv 1907.12278. URL del proyecto: https://ar5iv.labs.arxiv.org/html/1907.12278
- Qué dice: "The dipole configuration is made out of monopole, anti-monopole pair."
- Dónde surgió: hiperesfera-investigacion.md, §9 (sin nombrar autores).
- Para qué en el MGT: existe un dipolo de Kaluza–Klein.
- Estado: verificado (ar5iv; autores y cita). El año 2019 lo deduzco del número de arXiv.

#### Li, H.; Wang, J. (2026). *Conformal symmetry in force-free electrodynamics*.
- Datos: arXiv 2602.22262 (25 feb 2026; v2 26 mar 2026). URL del proyecto: https://arxiv.org/html/2602.22262
- Qué dice: la electrodinámica sin fuerza es "invariant under Möbius transformations"; según el archivo, una inversión lleva líneas paralelas a "a standard dipole solution".
- Dónde surgió: hiperesfera-investigacion.md, §9.
- Para qué en el MGT: el dipolo como imagen de un campo uniforme por inversión (relación con 0 ↔ ∞).
- Estado: verificado (arXiv) en título, autores y la invariancia de Möbius. La frase sobre el dipolo no está en el resumen; no la verifiqué en el cuerpo.

#### Folgers, C. (2023). *The magnetic monopole* (Substack).
- Datos: https://chrisfolgers.substack.com/p/the-magnetic-monopole
- Qué dice: "we only see a projection of the real magnetic field, which exists in four dimensions".
- Dónde surgió: hiperesfera-investigacion.md, §9, marcado "Especulativo, sin revisión", "sin matemática verificable".
- Para qué en el MGT: único texto que dice algo parecido a la idea de Dan; no sirve de respaldo.
- Estado: verificado (el archivo, con la URL de Substack). Su contenido es especulativo y no tiene revisión por pares.

---

### 5. Intercambio de partículas, espín y estadística

#### Leinaas, J. M.; Myrheim, J. (1977). *On the theory of identical particles*.
- Datos: Il Nuovo Cimento B 37 (1), 1–23 (11 ene 1977). DOI 10.1007/BF02727953.
- Qué dice: en 3 dimensiones o más, intercambiar dos partículas da solo +1 (bosones) o −1 (fermiones); en 2 dimensiones es una trenza.
- Dónde surgió: hiperesfera-investigacion.md, §8.
- Para qué en el MGT: hipótesis de correspondencia: conmutar es una isología explícita; si dos cambios dan el inicio es simétrica con signo ±1 (3D), si no, trenzada (2D). ij = −ji y el signo de la vuelta de 360° se relacionan por espín–estadística.
- Estado: verificado (el archivo lo marca así; confirmé los datos en Wikipedia, "Anyon": fuente secundaria).

#### Wilczek, F. (1982). *Quantum mechanics of fractional-spin particles*.
- Datos: Physical Review Letters 49 (14), 957–959 (4 oct 1982). DOI 10.1103/PhysRevLett.49.957. URL del proyecto: https://users.fuw.edu.pl/~pzdybel/WilczekAnyon.pdf
- Qué dice: "I will call them generically anyons."
- Dónde surgió: hiperesfera-investigacion.md, §8.
- Para qué en el MGT: el caso trenzado (2D) de la conmutación.
- Estado: verificado (el archivo cita el texto; confirmé los datos en Wikipedia, "Anyon"). Aviso: Wilczek publicó dos artículos en 1982; el que dice "anyons" según la URL del archivo no lo comprobé contra el número de páginas.

#### Baez, J. *Spin, statistics, CPT and all that jazz* (página de divulgación).
- Datos: https://math.ucr.edu/home/baez/spin_stat.html
- Qué dice: intercambiar dos partículas idénticas y girar una 360° "must have the same effect on the phase".
- Dónde surgió: hiperesfera-investigacion.md, §8.
- Para qué en el MGT: une el signo de la vuelta de 360° con el del intercambio.
- Estado: verificado (el archivo, "divulgación"). El título de la página no está en el archivo; lo doy como el de esa URL sin haberla abierto.

---

### 6. Relatividad, espinores y gravedad cuántica

#### Penrose, R. (1959) y Oblak, B. [Lorentz como Möbius en la esfera celeste].
- Datos: Oblak, arXiv 1508.00920 (https://arxiv.org/pdf/1508.00920); Baez, página sobre Penrose: https://math.ucr.edu/home/baez/physics/Relativity/SR/penrose.html. Título de Penrose 1959 no dado.
- Qué dice: las transformaciones de Lorentz actúan en la esfera celeste como transformaciones de Möbius ("This is precisely the standard expression of Möbius transformations", Oblak), y SL(2,ℂ), el grupo de los espinores, es "the double cover" del grupo de Lorentz conexo (Oblak, §2.3.2).
- Dónde surgió: hiperesfera-investigacion.md, §10.
- Para qué en el MGT: la misma esfera de Riemann es la de Bloch del qubit y el cielo de un observador; por eso la hiperesfera toca la cuántica y la relatividad.
- Estado: verificado (el archivo, con esas URL). Penrose 1959: solo vía fuente secundaria.

#### Geroch, R. (1968). *Spinor structure of space-times in general relativity. I*.
- Datos: Journal of Mathematical Physics 9 (11), 1739–1744 (1 nov 1968). DOI 10.1063/1.1664507. URL del proyecto: https://ncatlab.org/nlab/files/Geroch-SpinorStructureI.pdf
- Qué dice: "M has a spinor structure if and only if there exists on M a global system of (orthonormal) tetrads".
- Dónde surgió: hiperesfera-investigacion.md, §10; conversación del canal, 17 dic 04:36Z ("los electrones (espinores) solo pueden existir en un espacio-tiempo curvo si ese espacio tiene una 'estructura de espín'. Es uno de los lugares donde las dos teorías se tocan").
- Para qué en el MGT: punto de contacto entre gravedad y cuántica (el Fin del MGT).
- Estado: verificado (el archivo cita el original; confirmé los datos en Scilit).

#### Sciama, D. W. (1962). [espacio-tiempo con torsión y campos de espinores].
- Datos: título no dado. Fuente usada: https://ar5iv.arxiv.org/html/0907.0934
- Qué dice: el espacio-tiempo necesita torsión "to accommodate spinor fields".
- Dónde surgió: hiperesfera-investigacion.md, §10.
- Para qué en el MGT: igual que Geroch.
- Estado: verificado en fuente secundaria (artículo de arXiv 0907.0934 que lo cita, según el archivo).

#### Penrose, R. (1967). [twistores].
- Datos: no se dan.
- Qué dice: los twistores buscan unir cuántica y relatividad desde espinores.
- Dónde surgió: hiperesfera-investigacion.md, §10.
- Para qué en el MGT: programa real de gravedad cuántica que usa el objeto de la hiperesfera (SU(2) y espinores).
- Estado: solo mencionado (sin obra ni fuente propia).

#### Krasnov, K. (1997). *On the constant that fixes the area spectrum in canonical quantum gravity*.
- Datos: arXiv gr-qc/9709058. URL del proyecto: https://ar5iv.arxiv.org/html/gr-qc/9709058
- Qué dice: la gravedad de lazos usa "real SU(2) connections" y redes de espín "labelled by spins"; áreas proporcionales a √(j(j+1)).
- Dónde surgió: hiperesfera-investigacion.md, §10 (citado como "la gravedad de lazos", sin autor).
- Para qué en el MGT: la hiperesfera es SU(2), el objeto que usan esos programas; correspondencia legítima a guardar como hipótesis, sin afirmar que el modelo une gravedad y cuántica.
- Estado: verificado (ar5iv): las dos frases están en el texto. Corrección: el archivo no nombra al autor; es Krasnov.

#### Programas de gravedad cuántica: cuerdas, lazos, holografía (sin autores).
- Datos: —
- Qué dice: "Mapear el hueco: qué isologías conserva cada propuesta actual (cuerdas, lazos, holografía) y cuáles pierde" (15 dic 05:44Z). "Reconciliación: buscar una forma C que se reduzca a la relatividad a gran escala y a la cuántica a pequeña escala" (15 dic 05:45Z). En el chat original hubo una investigación profunda "Diagnóstico MGT de la gravedad cuántica" (notas de trabajo, mensajes 53–59).
- Dónde surgió: conversación del canal, 15 dic; notas de trabajo del hilo de contexto; v0.5 ("Se confirma en gravedad cuántica").
- Para qué en el MGT: es el Fin declarado (gravedad–cuántica como primer objetivo).
- Estado: solo mencionado.

#### Witten, E. (2026). *An Observer in de Sitter Space, and Rereading Everett*.
- Datos: arXiv 2610.04804 (https://arxiv.org/pdf/2610.04804); según el texto, para un número especial de International Journal of Modern Physics A dedicado a 't Hooft.
- Qué dice: relee el artículo de estados relativos de Everett y define la entropía del espacio de de Sitter desde el observador.
- Dónde surgió: versiones/v0.5.md, "Qué es nuevo y qué no": "La física declara el foco, no el fin — Se confirma en gravedad cuántica — Witten 2026; De Vuyst y otros"; y en "Lecturas, en orden".
- Para qué en el MGT: precedente de que la física declara el foco (el observador) y no el fin.
- Estado: verificado (arXiv: título y autor). El uso que hace el MGT es lectura del chat original.

#### De Vuyst y otros (sin año ni obra).
- Datos: —
- Qué dice: junto a Witten 2026, respaldo de "La física declara el foco, no el fin".
- Dónde surgió: versiones/v0.5.md.
- Para qué en el MGT: igual que Witten.
- Estado: solo mencionado.

#### Weinberg, S. [seguridad asintótica].
- Datos: no se dan.
- Qué dice: "supone que el acoplamiento de la gravedad tiende a un punto fijo cuando la energía tiende a infinito. Es una hipótesis, no un resultado."
- Dónde surgió: preguntas.md, Q1; consideraciones.md, "Lecturas del MGT" ("seguridad asintótica"); conversación del canal, 15 dic 15:40Z.
- Para qué en el MGT: ejemplo de reconciliar llevando al infinito (Q1, TR-11).
- Estado: solo mencionado.

#### Hawking, S. W. (1976). *Breakdown of predictability in gravitational collapse*.
- Datos: Physical Review D 14 (10), 2460–2473 (15 nov 1976). DOI 10.1103/PhysRevD.14.2460.
- Qué dice: "La cuántica conserva la información y un agujero negro parece borrarla"; "Sin resolver: caso abierto entre gravedad y cuántica". En la conversación: "la mecánica cuántica dice que la información nunca se pierde, y los agujeros negros parecen destruirla" (15 dic 19:48Z).
- Dónde surgió: consideraciones.md, "Casos históricos candidatos…" ("Paradoja de la información (Hawking, 1976)"); notas de trabajo del hilo principal.
- Para qué en el MGT: caso abierto de pérdida de información en el Fin (gravedad–cuántica); IN-01 e IN-02.
- Estado: verificado (Scilit; el archivo da solo "Hawking, 1976", sin título). Que el artículo de 1976 sea el que plantea la paradoja es la atribución usual; no leí el texto.

#### Clifford, William K. (leído en 1870; publicado en 1876). "On the Space-Theory of Matter".
- Datos: *Proceedings of the Cambridge Philosophical Society* 2 (1876): 157–158. Comunicado a la sociedad el 21 feb 1870 (según Wikipedia). Reimpreso en M. Čapek (ed.), *The Concepts of Space and Time*, Boston Studies in the Philosophy of Science 22, Springer, Dordrecht, 1976, DOI 10.1007/978-94-010-1727-5_50.
  - Texto completo en una copia de Wikisource (2022): https://kwx.liehendr.com/content/wikisource_en_all_maxi_2022-09/A/On_the_Space-Theory_of_Matter
  - Datos: nLab, https://ncatlab.org/nlab/show/On+the+Space-Theory+of+Matter ; Springer, https://rd.springer.com/chapter/10.1007/978-94-010-1727-5_50 ; Wikipedia, https://en.wikipedia.org/wiki/William_Kingdon_Clifford
- Qué dice:
  - "I hold in fact (1) That small portions of space are in fact of a nature analogous to little hills on a surface which is on the average flat".
  - "(2) That this property of being curved or distorted is continually being passed on from one portion of space to another after the manner of a wave."
  - "(3) That this variation of the curvature of space is what really happens in that phenomenon which we call the motion of matter, whether ponderable or etherial."
  - "(4) That in the physical world nothing else takes place but this variation, subject (possibly) to the law of continuity."
  - Parte de Riemann: los axiomas de la geometría pueden no valer "for very small portions" del espacio.
- Dónde surgió: conversación del canal, 17 dic, 05:28 (respuesta del agente, punto 31); Dan pidió guardarla, 17 dic, 06:22.
- Para qué en el MGT:
  - Precedente de la hipótesis de Dan del 17 dic: la gravedad, como el campo magnético, sería una curvatura de la forma del universo.
  - Clifford va más lejos: todo lo que pasa sería variación de curvatura.
  - Ojo: Clifford habla de materia y movimiento, no de gravedad. Lo de "anticipó la relatividad general" es una lectura posterior (E. T. Bell, 1940, citado en Wikipedia).
- Estado: verificado (texto completo en la copia de Wikisource; datos en nLab y Springer). La fecha del 21 feb 1870 y la lectura de Bell vienen de Wikipedia (secundaria). El escaneo del vol. 2 en archive.org solo dio texto de 1866–1867 y no llegué a la p. 157.

#### Misner, C. W. y Wheeler, J. A. (1957). "Classical physics as geometry: Gravitation, electromagnetism, unquantized charge, and mass as properties of curved empty space".
- Datos: *Annals of Physics* 2(6) (1957): 525–603, DOI 10.1016/0003-4916(57)90049-0. Título, subtítulo, autores, año y DOI en MaRDI/zbMATH: https://portal.mardi4nfdi.de/wiki/Publication:769001 . Volumen, número y páginas en Wikipedia, "Geometrodynamics": https://en.wikipedia.org/wiki/Geometrodynamics
- Qué dice (Wikipedia, no el artículo): el programa de Wheeler busca "mass without mass", "charge without charge" y "field without field". Con Misner lo desarrolló en la "already-unified field theory", que "partially unifies gravitation and electromagnetism, yielding charge without charge". "The origin of this idea can be found in … William Kingdon Clifford's works."
- Dónde surgió: conversación del canal, 17 dic, 05:28 (respuesta del agente, punto 31); Dan pidió guardarla, 17 dic, 06:22.
- Para qué en el MGT:
  - La carga y la masa como forma del espacio, sin "cosa" aparte: sería la forma sin un fondo material.
  - Es la versión moderna de Clifford.
  - Sirve para la hipótesis de Dan del 17 dic (gravedad y campo magnético como curvatura).
- Estado: verificado en fuente secundaria (MaRDI para título, subtítulo y DOI; Wikipedia para volumen, páginas y frases). No leí el artículo ni su resumen: Elsevier no dejó leer la página, y ADS y Scilit redirigieron a páginas sin contenido. Wikipedia no dice que "mass without mass" y "charge without charge" estén con esas palabras en el artículo de 1957.

#### Wheeler, John Archibald (1962). *Geometrodynamics*.
- Datos: Academic Press, Nueva York, [1962], 334 pp., serie "Società italiana di fisica. Questioni di fisica moderna", v. 1; LCCN 62013645; OCLC 01317194. Ficha de la biblioteca de Texas A&M: https://libcat.library.tamu.edu/Record/in00000044264/Details . Wikipedia lo fecha en 1963 con el mismo LCCN.
- Qué dice: no lo leí. La ficha da como materias "Unified field theories" y "Generalized spaces".
- Dónde surgió: conversación del canal, 17 dic, 05:28 (respuesta del agente, punto 31); Dan pidió guardarla, 17 dic, 06:22.
- Para qué en el MGT: libro de referencia de la geometrodinámica, si hace falta citar a Wheeler con una obra.
- Estado: verificado (ficha de biblioteca) solo en los datos; el contenido no se comprobó.

#### Wheeler, J. A. (1962 [1960]). "Curved empty space as the building material of the physical world: an assessment".
- Datos: en E. Nagel, P. Suppes y A. Tarski (eds.), *Logic, Methodology and Philosophy of Science*, Stanford University Press, 1962. Las páginas no se dan. Fuente: Wikipedia, "Geometrodynamics" y "William Kingdon Clifford".
- Qué dice: según Wikipedia, en el congreso de Stanford de 1960 Wheeler presentó la geometrodinámica "crediting Clifford as the initiator".
- Dónde surgió: no salió en la conversación; es el puente documentado entre Clifford y Wheeler.
- Para qué en el MGT: une a Clifford (1876) con Misner y Wheeler (1957).
- Estado: verificado en fuente secundaria (Wikipedia).

#### 't Hooft, G. (1993). "Dimensional Reduction in Quantum Gravity".
- Datos: arXiv:gr-qc/9310026, enviado el 19 oct 1993 (v2 revisada el 20 mar 2009): https://arxiv.org/abs/gr-qc/9310026 . La página no da revista.
- Qué dice: "the observable degrees of freedom can best be described as if they were Boolean variables defined on a two-dimensional lattice". Lo que se puede observar en 3D cabe en una red de bits en 2D.
- Dónde surgió: hiperesfera-investigacion.md, §25c (Dan, punto 8.2).
- Para qué en el MGT: contraejemplo a "bajar de dimensión siempre pierde"; el archivo lo marca como conjetura con evidencia, no teorema.
- Estado: verificado (resumen de arXiv leído).

#### Susskind, Leonard (1995). "The World as a Hologram".
- Datos: *Journal of Mathematical Physics* 36(11) (1 nov 1995): 6377–6396, DOI 10.1063/1.531249 (ficha de Crossref leída). arXiv:hep-th/9409089, enviado el 19 sep 1994: https://arxiv.org/abs/hep-th/9409089
- Qué dice: según 't Hooft, el mundo tridimensional debe ser "an image of data that can be stored on a two dimensional projection", como un holograma; esa descripción "only requires one discrete degree of freedom per Planck area".
- Dónde surgió: hiperesfera-investigacion.md, §25c (Dan, punto 8.2).
- Para qué en el MGT: igual que 't Hooft: la frontera guarda todo; caso de transformación a menos dimensiones sin pérdida (conjetural).
- Estado: verificado (resumen de arXiv y ficha de Crossref leídos).

#### Bousso, Raphael (2002). "The holographic principle".
- Datos: *Reviews of Modern Physics* 74, 825, DOI 10.1103/RevModPhys.74.825 (dado en la página de arXiv; volumen y página leídos del DOI, número no confirmado). arXiv:hep-th/0203101, enviado el 12 mar 2002: https://arxiv.org/abs/hep-th/0203101
- Qué dice: "the area of any surface limits the information content of adjacent spacetime regions"; sobre su origen: "It has yet to be explained."
- Dónde surgió: hiperesfera-investigacion.md, §25c (Dan, punto 8.2).
- Para qué en el MGT: la gravedad limita cuánto cabe dentro y por eso la frontera basta; el origen sigue abierto.
- Estado: verificado (resumen de arXiv leído). No abrí la ficha de la revista.

---

### 7. Casos de "la forma que faltaba"

#### Pauli, W. (1930). *Carta a los "Liebe Radioaktive Damen und Herren"* (4 dic 1930).
- Datos: carta a los físicos reunidos en Tübingen. Transcripción: https://www.pp.rhul.ac.uk/~ptd/TEACHING/PH2510/pauli-letter.html
- Qué dice: "I have hit upon a desperate remedy to save the 'exchange theorem' of statistics and the law of conservation of energy." Pauli llamó "neutrón" a la partícula; Fermi la llamó neutrino. En el MGT: "La energía de la desintegración beta no se conservaba"; forma recuperada: "Una partícula neutra y ligera que se lleva la energía (PR-8)". v0.5: "Agregar una forma: el neutrino (detectado en 1956)".
- Dónde surgió: consideraciones.md (casos candidatos; PR-8; FI-01 "En Pauli, S1-02, desenfocar la conservación de la energía era la opción equivocada"; TR-01; FF-02); versiones/v0.5.md (retrodicción aprobada); archivo/contexto.md (criterio v0); conversación del canal, 15 dic 22:12Z.
- Para qué en el MGT: caso tipo de agregar una forma frente a desenfocar (FI-01, TR-01, PR-8, IN-01); retrodicción S1-02.
- Estado: verificado en fuente secundaria (transcripción de la carta en Royal Holloway; CERN la confirma). La detección de 1956 no la verifiqué.

#### Bothe, W.; Geiger, H. (1925). *Über das Wesen des Comptoneffekts; ein experimenteller Beitrag zur Theorie der Strahlung*.
- Datos: Zeitschrift für Physik 32 (1), 639–663 (según Wikipedia).
- Qué dice: coincidencias fotón–electrón que confirman la conservación de la energía en cada evento, contra la teoría BKS (Bohr, Kramers y Slater, 1924). En v0.5: "Bohr proponía desenfocar la conservación de la energía, ya confirmada evento por evento (Bothe y Geiger, 1925)".
- Dónde surgió: versiones/v0.5.md, retrodicción de Pauli 1930.
- Para qué en el MGT: el peso de un supuesto = cuántas isologías lo sostienen en otros terrenos.
- Estado: verificado en fuente secundaria (Wikipedia, "Bothe–Geiger coincidence experiment"). Matiz: Bothe y Geiger refutaron la BKS de 1924; la propuesta de Bohr de abandonar la conservación ante la desintegración beta es posterior (hacia 1929–1930). Las dos propuestas son de Bohr, pero son distintas.

#### Le Verrier, U.; Adams, J. C. (1846). [predicción de Neptuno].
- Datos: sin obra. Le Verrier presentó la posición a la Academia de Ciencias de París el 31 ago 1846; Galle y d'Arrest lo encontraron el 23 sep 1846 a menos de 1° de lo predicho; Adams hizo cálculos en 1845–1846 (APS News, agosto de 2020).
- Qué dice: "La órbita de Urano se desviaba de lo calculado"; forma recuperada: "Un planeta más allá, con su posición predicha (PR-8)".
- Dónde surgió: consideraciones.md, casos candidatos y PR-8; TR-01 ("Neptuno, S1-04. En contra: Vulcano, S1-04"); conversación del canal, 15 dic 22:12Z; inventario.md P18.
- Para qué en el MGT: agregar una forma (PR-8, IN-01); contraste con Vulcano.
- Estado: verificado en fuente secundaria (APS News, "This Month in Physics History").

Corriente de desplazamiento (Maxwell): ver la entrada de Maxwell en la sección 3.

---

### 8. Física de la computación

#### Landauer, R. (1961). *Irreversibility and heat generation in the computing process*.
- Datos: IBM Journal of Research and Development 5 (3), 183–191 (1 jul 1961). DOI 10.1147/rd.53.0183.
- Qué dice: "Borrar un bit cuesta al menos kT ln 2 de energía: la información perdida pasa al entorno como entropía". En la conversación: "borrar información cuesta energía y produce entropía. O sea, perder información es justo lo que le da dirección al tiempo" (15 dic 19:48Z).
- Dónde surgió: consideraciones.md, "Tres caminos para recuperar" y casos candidatos ("Principio de Landauer (1961)"); correspondencias/logica/sistema.md (§ pérdidas); conversación del canal, 15 dic 19:48Z y 16 dic 00:45Z; inventario.md P18.
- Para qué en el MGT: perder información tiene costo físico; justifica IN-02 e IN-04 y el segundo camino de recuperación (guardar antes).
- Estado: verificado (metadatos de Scilit/Crossref). El valor kT ln 2 es el resultado conocido; no lo leí en el texto.

#### Bennett, C. H. (1973). *Logical reversibility of computation*.
- Datos: IBM Journal of Research and Development 17 (6), 525–532 (nov 1973). DOI 10.1147/rd.176.0525. URL del proyecto: https://www.cs.princeton.edu/courses/archive/fall06/cos576/papers/bennett73.html
- Qué dice: "cualquier cómputo se vuelve reversible si guarda todos sus resultados intermedios y después se deshace de ellos recorriendo los pasos al revés"; "si guardas el historial de pasos, no pierdes información ni pagas el costo de Landauer" (16 dic 00:45Z).
- Dónde surgió: consideraciones.md, "Tres caminos" y "Fuentes"; correspondencias/resumen.md, punto 12; conversación del canal, 16 dic 00:45Z (respuesta a Dan sobre el orden de los ordinales); notas de trabajo ("Fuentes leídas: Bennett 1973 IBM J. Res. Dev. 17:525–532").
- Para qué en el MGT: segundo camino de recuperación; IN-04; respuesta a Dan: guardar el orden recupera información.
- Estado: verificado (el hilo lo leyó en la copia de Princeton; confirmé volumen, número y DOI en Scilit).

#### Toffoli, T. (1980). *Reversible computing*.
- Datos: memorando técnico del MIT, MIT/LCS/TM-151, febrero de 1980: https://dspace.mit.edu/bitstream/handle/1721.1/148978/MIT-LCS-TM-151.pdf (también salió en ICALP 1980; eso no lo confirmé).
- Qué dice: la compuerta reversible pasa sus entradas a la salida y la última salida es la última entrada XOR el AND de las demás; "hacen y, o y no sin perder nada, porque cargan las entradas junto con la salida".
- Dónde surgió: correspondencias/logica/sistema.md (§ pérdidas y tabla de conectivas: "Guardar las entradas (Toffoli)"); consideraciones.md, IN-04 ("Toffoli, 1980"); correspondencias/resumen.md, punto 12.
- Para qué en el MGT: IN-04 "Transformar sin perder"; grado de pérdida de ∧, ∨ y → (necesitan guardar las dos entradas).
- Estado: verificado (memorando del MIT, febrero de 1980). La versión en las actas de ICALP no la verifiqué.

#### Fredkin, E.; Toffoli, T. (1982). *Conservative logic*.
- Datos: International Journal of Theoretical Physics 21, 219–253 (abril de 1982). DOI 10.1007/BF01857727.
- Qué dice: compuertas reversibles y conservativas.
- Dónde surgió: correspondencias/logica/sistema.md ("Toffoli, 1980; Fredkin y Toffoli, 1982").
- Para qué en el MGT: igual que Toffoli (IN-04).
- Estado: verificado (Springer).

#### Compuerta CNOT y compuertas cuánticas (sin autor).
- Datos: —
- Qué dice: "Las compuertas cuánticas tienen que ser así" (reversibles); ⊕ y ↔ se recuperan guardando una entrada (CNOT); ∧, ∨ y → necesitan las dos (Toffoli).
- Dónde surgió: correspondencias/logica/sistema.md.
- Para qué en el MGT: grados de pérdida de las conectivas.
- Estado: solo mencionado (conocimiento estándar).

---

### 9. Dualidades físicas y límites (0 ↔ ∞)

#### Kramers, H. A.; Wannier, G. H. (1941). *Statistics of the two-dimensional ferromagnet. Part I*.
- Datos: Physical Review 60 (3), 252–262 (1 ago 1941). DOI 10.1103/PhysRev.60.252.
- Qué dice: el modelo de Ising a baja temperatura corresponde a otro a alta temperatura.
- Dónde surgió: pruebas/E6/diseno.md, "Casos" (candidatos "ya identificados, por verificar"); los hilos ("E6 candidatos: Kramers-Wannier 1941…"); notas de trabajo del hilo principal (16 dic).
- Para qué en el MGT: caso de dualidad por inversión x ↦ c/x en la prueba E6 (¿la inversión intercambia foco y fin?, Q1).
- Estado: verificado (Scilit con DOI; Scilit pone por error "Physical Review B"). E6 lo daba "por verificar".

#### Montonen, C.; Olive, D. I. (1977). *Magnetic monopoles as gauge particles?*
- Datos: Physics Letters B 72 (1), 117–120. DOI 10.1016/0370-2693(77)90076-4.
- Qué dice: dualidad S: una teoría con acoplamiento fuerte equivale a otra con acoplamiento débil.
- Dónde surgió: pruebas/E6/diseno.md; los hilos; notas de trabajo.
- Para qué en el MGT: caso de E6 (variable: acoplamiento).
- Estado: verificado en fuente secundaria (Wikipedia, "Montonen–Olive duality"). E6 lo daba "por verificar".

#### Dualidad T (teoría de cuerdas; sin autor ni obra).
- Datos: —
- Qué dice: "un radio R y un radio α′/R dan la misma física: llevar el radio a cero equivale a llevarlo a infinito" (preguntas.md Q1); "lo muy pequeño y lo muy grande serían la misma forma vista desde lados opuestos" (15 dic 15:37Z).
- Dónde surgió: preguntas.md, Q1; consideraciones.md, "Lecturas del MGT"; pruebas/E6/diseno.md; conversación del canal, 15 dic 15:37Z.
- Para qué en el MGT: caso donde 0 e ∞ son lo mismo (Q1); caso de E6.
- Estado: solo mencionado; las notas de trabajo dicen "verificar dualidad T y circuitos antes de sellar" (no verificada).

#### Dualidad de circuitos (resistencia y conductancia; sin autor).
- Datos: —
- Qué dice: un circuito con su dual.
- Dónde surgió: pruebas/E6/diseno.md.
- Para qué en el MGT: caso de E6.
- Estado: solo mencionado (el hilo lo deja sin verificar).

#### Límites c → ∞ y ħ → 0 (sin autor).
- Datos: —
- Qué dice: "Con c → ∞ la mecánica relativista recupera la de Newton; con ħ → 0 la cuántica recupera la clásica." Glosario: "v/c → 0 deja la mecánica de Newton".
- Dónde surgió: preguntas.md, Q1; consideraciones.md, "Lecturas del MGT"; glosario.md ("Llevar a cero"); conversación del canal, 15 dic 15:40Z.
- Para qué en el MGT: el infinito como extremo también reconcilia (TR-11; Q1).
- Estado: solo mencionado (conocimiento estándar).

#### Dualidad onda–partícula: de Broglie (1924); Bohr, complementariedad (1927).
- Datos: sin obras.
- Qué dice: dualidad que la historia ya reconcilió; candidato "Onda y partícula: lo mismo con de Broglie (1924) y la complementariedad de Bohr (1927)".
- Dónde surgió: pruebas/candidatos.md (propuesta del canal, 16 dic; nota "Las fechas de las reconciliaciones están sin verificar"); conversación del canal, 16 dic 17:31Z; inventario.md P14.
- Para qué en el MGT: candidato de prueba de "descubrir como si no se hubiera descubierto".
- Estado: solo mencionado (candidato de prueba; el archivo marca las fechas sin verificar).

#### Control de E6: carga, paridad, inversión del tiempo (x ↦ −x).
- Datos: —
- Qué dice: dualidades por x ↦ −x, en las que la hipótesis predice que foco y fin no se intercambian.
- Dónde surgió: pruebas/E6/diseno.md.
- Para qué en el MGT: grupo de control de E6.
- Estado: solo mencionado.

---

### 10. Einstein, E = mc² y el principio de correspondencia

#### Einstein, A. (1905). *Ist die Trägheit eines Körpers von seinem Energieinhalt abhängig?* (E = mc²).
- Datos: Annalen der Physik 18 (13), 639–641 (bibcode: vol. 323); recibido 27 sep 1905, publicado 21 nov 1905 (Wikipedia, "Annus mirabilis papers").
- Qué dice: el MGT lee E = mc² como cadena de MGT anidados (E = X, X = m·Y, Y = c·c; c² es la forma final de un MGT y la inicial del siguiente); isología "descubierta"; "E = mc² dice que son equivalentes" (materia y energía).
- Dónde surgió: versiones/v0.5.md ("Ecuaciones como MGT"); consideraciones.md (TR-10 y tabla "Lecturas del MGT"); historial.md (W2, W12); inventario.md H05; preguntas.md (cuadro 2 × 2 de Dan, materia/energía); pruebas/candidatos.md ("Masa y energía… Einstein, 1905", Dan, 16 dic); conversación del canal, 15 dic 15:31Z, 16 dic 16:15Z y 16:43Z.
- Para qué en el MGT: definición "una igualdad es un MGT" (W2); anidamiento (TR-10, H05); candidato de prueba.
- Estado: verificado en fuente secundaria (Wikipedia, "Annus mirabilis papers"). candidatos.md marca la fecha sin verificar.

#### Einstein, A. (1905). *Zur Elektrodynamik bewegter Körper*.
- Datos: Annalen der Physik 17 (10), 891–921 (bibcode: vol. 322); recibido 30 jun 1905, publicado 26 sep 1905 (Wikipedia, "Annus mirabilis papers").
- Qué dice: retrodicción "Einstein 1905": "La transformación de Galileo no conserva la forma de las ecuaciones de Maxwell" → "Desenfocar el tiempo absoluto"; aportes: inventario de supuestos; isología no reconocida ("Lorentz ya tenía las ecuaciones"); "un desenfoque a medias conserva los epiciclos (Poincaré)".
- Dónde surgió: versiones/v0.5.md ("Retrodicción" y "Resultados de retrodicción"); consideraciones.md (FI-01 "Einstein 1905, S1-01"; FI-02 "Poincaré frente a Einstein, S1-01"; FF-01); archivo/contexto.md (criterio v0).
- Para qué en el MGT: caso fundador del método (desenfocar un supuesto); FI-01, FI-02, FF-01.
- Estado: verificado en fuente secundaria (Wikipedia). Lorentz, Poincaré y Galileo: solo mencionados.

#### Ecuación de campo de Einstein como "geometría menos materia igual a cero" (sin obra).
- Datos: —
- Qué dice: "la ecuación de Einstein se puede escribir como geometría menos materia igual a cero, o sea que reconcilia dos formas haciendo que su diferencia desaparezca" (con el matiz de que el cero los iguala en valor, no en forma).
- Dónde surgió: conversación del canal, 15 dic 15:35Z.
- Para qué en el MGT: reconciliar igualando a cero (Q1; A = 0 = B).
- Estado: solo mencionado.

#### Principio de equivalencia: "gravedad = aceleración" (sin obra).
- Datos: —
- Qué dice: ejemplo de isología "descubierta", junto a E = mc².
- Dónde surgió: versiones/v0.5.md ("Ecuaciones como MGT").
- Para qué en el MGT: tipo de isología que se busca.
- Estado: solo mencionado.

#### Bohr, N. [principio de correspondencia].
- Datos: sin obra.
- Qué dice: "Reconciliación: una forma nueva C con isología parcial con A en el terreno de A y con B en el de B. Generaliza el principio de correspondencia de Bohr." Más tarde se quitó Bohr del MGT por la regla de no poner ejemplos (V4; D03).
- Dónde surgió: versiones/v0.5.md; archivo/contexto.md; historial.md (V4); pruebas/hallazgos.md (D03); conversación del canal, 15 dic 05:45Z y 06:15Z.
- Para qué en el MGT: precedente de la definición de reconciliación.
- Estado: solo mencionado.

#### Noether, E. (1918). [simetría y conservación].
- Datos: sin obra.
- Qué dice: "Su enlace con la física (simetría y conservación, Noether, 1918) queda para el peldaño de física."
- Dónde surgió: correspondencias/matematica/algebra.md.
- Para qué en el MGT: invariancia del MGT como grupo de simetrías; pendiente para física.
- Estado: solo mencionado.

#### Born, M. [regla de Born: amplitud compleja, probabilidad real].
- Datos: sin obra.
- Qué dice: "En cuántica, la amplitud es un número complejo y lo que se mide es real (la probabilidad es el cuadrado de su magnitud). El parecido con potencial y realizado es lectura nuestra."
- Dónde surgió: preguntas.md (Q1, quinta parte); notas de trabajo ("real/imaginario (Born)").
- Para qué en el MGT: dualidad real/imaginario frente a realizado/potencial.
- Estado: solo mencionado.

---

### 11. Casos físicos y astronómicos de la Serie 1 (retrodicciones)

Las 50 retrodicciones están registradas en el Doc "MGT — Banco de casos", que no está en las fuentes. Cada caso se nombra sin obra. Estado común: solo mencionado. No verifiqué fechas.

#### Dirac, P. A. M. (S1-03). [antimateria].
- Datos: —
- Qué dice: retrodicción aprobada; aporte: operación "reconocer lo que sobra".
- Dónde surgió: consideraciones.md, IS-02; archivo/contexto.md; notas de trabajo del hilo de contexto (mensajes 66–83).
- Para qué en el MGT: IS-02 "Reconocer lo que ya está".
- Estado: solo mencionado.

#### Planck, M. (S1-11). [cuantización].
- Datos: —
- Qué dice: caso aprobado con el criterio v2.
- Dónde surgió: consideraciones.md, FI-01; archivo/contexto.md.
- Para qué en el MGT: FI-01 (desenfocar un supuesto).
- Estado: solo mencionado.

#### Boltzmann, L. (S1-07).
- Datos: —
- Qué dice: aparece en la lista de unificaciones de la Serie 1.
- Dónde surgió: archivo/contexto.md, §3.
- Para qué en el MGT: retrodicción.
- Estado: solo mencionado.

#### Éter (S1-05).
- Datos: —
- Qué dice: "A medias: agregó y luego desenfocó tarde"; falta una regla para abandonar una forma provisional (v2).
- Dónde surgió: pruebas/hallazgos.md, F02; archivo/contexto.md.
- Para qué en el MGT: umbral para abandonar formas provisionales.
- Estado: solo mencionado.

#### Vulcano (S1-04). [perihelio de Mercurio].
- Datos: —
- Qué dice: "Eligió agregar una forma (un planeta), como en Neptuno; era la opción equivocada"; "Llevó la gravedad de Newton fuera del terreno donde estaba probada".
- Dónde surgió: pruebas/hallazgos.md, F01; consideraciones.md, TR-01 ("En contra: Vulcano"); archivo/contexto.md (criterio v1); historial.md (C3).
- Para qué en el MGT: primer fallo real; peso del supuesto según su terreno; principio de frontera.
- Estado: solo mencionado.

#### Einstein, Bohr y Bell (S1-45).
- Datos: —
- Qué dice: caso de la Serie 1 citado en IS-07 (agregar una medición que distinga).
- Dónde surgió: consideraciones.md, IS-07; hallazgos.md F06 (casos 38 y 45).
- Para qué en el MGT: salir de una suspensión con una medición nueva.
- Estado: solo mencionado.

#### Ondas gravitacionales (S1-38).
- Datos: —
- Qué dice: citado en IS-07 y como caso de suspensión.
- Dónde surgió: consideraciones.md, IS-07; hallazgos.md F06.
- Para qué en el MGT: suspender mientras ninguna medición distingue.
- Estado: solo mencionado.

#### Neutrinos más rápidos que la luz (S1-35).
- Datos: —
- Qué dice: citado en IS-06 (distinguir la medición de la forma), junto al Big Bang.
- Dónde surgió: consideraciones.md, IS-06.
- Para qué en el MGT: una predicción fallida puede ser un hueco de la medición.
- Estado: solo mencionado.

#### Big Bang (S1-31).
- Datos: —
- Qué dice: citado en IS-06.
- Dónde surgió: consideraciones.md, IS-06.
- Para qué en el MGT: igual que S1-35.
- Estado: solo mencionado.

#### Átomos (S1-39).
- Datos: —
- Qué dice: citado en FF-02 (predecir algo nuevo y medible).
- Dónde surgió: consideraciones.md, FF-02.
- Para qué en el MGT: FF-02.
- Estado: solo mencionado.

#### Paridad (S1-50).
- Datos: —
- Qué dice: caso de frontera de una forma (con Vulcano).
- Dónde surgió: historial.md, C3; hallazgos.md, F01.
- Para qué en el MGT: principio de frontera.
- Estado: solo mencionado.

#### Rayos N (S1-24).
- Datos: —
- Qué dice: caso de la Serie 1 (aparece en la lista de etiquetas S1).
- Dónde surgió: consideraciones.md.
- Para qué en el MGT: retrodicción de un error.
- Estado: solo mencionado.

#### Copérnico y Kepler (S1-14).
- Datos: —
- Qué dice: "A medias: desenfoque incompleto (epiciclos)"; v0.5: "La validación tardó casi 300 años".
- Dónde surgió: pruebas/hallazgos.md, F04; consideraciones.md, FI-02; versiones/v0.5.md.
- Para qué en el MGT: FI-02 "Desenfocar completo, no a medias".
- Estado: solo mencionado.

#### Aristarco (S1-29).
- Datos: —
- Qué dice: "Falló: debía suspender"; confundió predicción no medible con forma ad hoc (v3).
- Dónde surgió: pruebas/hallazgos.md, F06; archivo/contexto.md (criterio v3).
- Para qué en el MGT: IS-05 (aceptar, rechazar o suspender).
- Estado: solo mencionado.

#### Canales de Marte (S1-28).
- Datos: —
- Qué dice: caso de la Serie 1 (aparece en la lista de etiquetas S1).
- Dónde surgió: consideraciones.md.
- Para qué en el MGT: retrodicción de un error de medición.
- Estado: solo mencionado.

#### Bosón de Higgs; sólidos de Kepler; supersimetría (contraejemplos de v0.5).
- Datos: —
- Qué dice: Higgs: "Se agregaron formas y resultaron reales: no eran epiciclos"; sólidos de Kepler y supersimetría: "Elegantes y no confirmados".
- Dónde surgió: versiones/v0.5.md, "Objetivos y pruebas".
- Para qué en el MGT: registro de contraejemplos.
- Estado: solo mencionado.

---

### 12. Otras menciones

#### De Haro, S.; Butterfield, J. [dualidades en física].
- Datos: sin obra.
- Qué dice: aparece entre "precedentes no verificados" que hay que revisar.
- Dónde surgió: versiones/v0.5.md, "Pendientes".
- Para qué en el MGT: precedente posible sobre dualidades.
- Estado: solo mencionado (el archivo lo marca "no verificado").

## 3. Semiótica

#### Saussure, Ferdinand de (1916). *Cours de linguistique générale*.
- Datos: obra póstuma de 1916, armada con apuntes de clase de sus alumnos. El proyecto usa un extracto en línea de la traducción inglesa (*Course in General Linguistics*): https://www.umsl.edu/~gradyf/theory/CourseinGeneralLinguistics.htm. La página no da traductor, edición ni páginas.
- Qué dice: el signo une un concepto y una imagen acústica, que se renombran significado (*signifié*) y significante (*signifiant*): "replace concept and sound-image respectively by signified [signifie] and signifier [signifiant]". La imagen acústica es "the psychological imprint of the sound". "The bond between the signifier and the signified is arbitrary."
- Dónde surgió: Dan, 16 dic 23:49Z (5:49 PM): "Esa forma primaria sería un símbolo, y el foco primario sería su significante, no?". El agente corrigió a las 23:54Z: el significante es lo que se percibe (el "0"), y el foco primario queda más cerca del significado. Dan, 17 dic 00:26Z: "signo o símbolo, significante y significado. Cuál es cuál?". El agente, a las 00:26:45Z: el signo tiene dos caras, el objeto queda fuera de él y "Saussure no lo incluye. Por eso Peirce te encaja mejor". Archivos: MGT.md, hipótesis "Semiótica (16 dic, 5:49 PM)"; hiperesfera-investigacion.md §5, "Términos originales".
- Para qué en el MGT: fija qué parte de la fila es el símbolo (significante) y cuál el significado. Muestra que "forma y significado" mezclaba a Saussure y a Hjelmslev. Con eso, el campo "Forma" pasó a llamarse "Símbolo".
- Estado: verificado en un extracto en línea de la traducción inglesa (umsl.edu). Las tres citas están en la página. Faltan el traductor y las páginas; no abrí el original francés.

#### Hjelmslev, Louis (1943; trad. inglesa 1961). *Omkring sprogteoriens grundlæggelse* / *Prolegomena to a Theory of Language*.
- Datos: original danés en un *Festskrift* de la Universidad de Copenhague (Bianco Lunos Bogtrykkeri, Copenhague, 1943, pp. 3–113), también publicado aparte por Ejnar Munksgaard (1943). Segunda traducción inglesa revisada de Francis J. Whitfield, University of Wisconsin Press, Madison, 1961, v + 144 pp. Datos confirmados en la reseña del *Journal of Symbolic Logic* (Cambridge Core): https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/abs/louis-hjelmslev-omkring-sprogteoriens-grundlaeggelse-festskrift-udgivet-af-kobenhavns-universitet-i-anledning-af-universitetets-aarsfest-11-1943-bianco-lunos-bogtrykkeri-as-copenhagen1943-pp-3113-also-published-separately-by-ejnar-munksgaard-copenhagen-1943-louis-hjelmslev-prolegomena-to-a-theory-of-language-second-revised-english-translation-of-the-preceding-by-francis-j-whitfield-the-university-of-wisconsin-press-madison1961-v-144-pp/8E155F1B4E83B0B11773C98B7FDABB61
- Qué dice: dos planos, expresión y contenido, cada uno con forma y sustancia, sobre un *purport* (danés *mening*; materia). Tres términos por plano: purport (sin forma), forma (red de relaciones) y sustancia (el purport ya formado). Ejemplo de literariness: en la expresión, "an expression-form (the words), and an expression-substance (the material of the words)". Los dos planos son solidarios: "An expression is expression only by virtue of being an expression of a content" (blog de Turku, p. 30). Citas:
  - "the amorphous 'thought-mass'" (literariness.org, como "Hjelmslev 1963: 52");
  - "purport is unformed, not in itself subjected to formation but simply susceptible to formation" (literariness, "1963: 76");
  - "an algebra of language operating with unnamed entities" (literariness, "1963: 79");
  - la forma se proyecta sobre el purport "just as an open net casts its shadow down on an undivided surface" (p. 57 según Taverniers 2008 y steinea.ca; el blog de la Universidad de Turku da pp. 35–36, sin decir la edición). La sombra es la sustancia: las sustancias del contenido y de la expresión "appear by the form's being projected on to the purport" (misma cita del blog de Turku);
  - la forma y sus dos funtivos existen solo por la función de signo: "By virtue of the sign function and only by virtue of it, exists its two functives… the content-form and the expression-form" (blog de Turku, pp. 35–36);
  - cada lengua forma la misma masa de otra manera: "Each language lays down its own boundaries within the amorphous 'thought-mass'" (blog de Turku, p. 32) e "incongruence within one and the same zone of purport turns up everywhere" (literariness, "1963: 54"). La forma no es fija entre lenguas.
- Dónde surgió: hiperesfera-investigacion.md §5 (17 dic) y §12, "Las fuentes originales". Conversación, 17 dic 04:16Z: "la 'forma' es de Hjelmslev". El 17 dic a las 04:36Z (10:36 PM del 16 dic), punto 17: "en semiótica 'forma' tiene un sentido técnico de Hjelmslev". Volvió a salir en la conversación del canal, 17 dic, 05:28 (respuesta del agente, punto 17: la forma como red que proyecta su sombra sobre el purport); Dan pidió guardarla, 17 dic, 06:22.
- Para qué en el MGT: es lo más cercano al fondo (fondo ~ purport), con el orden invertido: en Hjelmslev las entidades sin nombre están en la forma; en el MGT, el foco sin nombre va antes de la forma. También es el origen técnico de "forma" en semiótica. Si fondo ~ purport y forma ~ forma, el tercer término de Hjelmslev, la sustancia, es la sombra: lo que se ve cuando la forma cae sobre el fondo. En el MGT no tiene nombre todavía. Nota: en Hjelmslev la forma varía de una lengua a otra.
- Estado: verificado en fuente secundaria, igual que en el archivo, que dice "vía fuentes secundarias; no abrí el original". El archivo explica que el libro tiene derechos de autor, que archive.org solo lo presta con inicio de sesión y que Google Books no da vista previa. Lo que encontré:
  - "open net… undivided surface" **no está** en literariness.org, la fuente que cita el archivo. Está, con la p. 57, en Taverniers (2008), "Hjelmslev's semiotic model of language: An exegesis" (*Semiotica*), y en https://steinea.ca/2017/07/31/hjelmslev/; también en https://blogit.utu.fi/landd/2021/06/08/n-articulations/ (pp. 35–36, sin edición).
  - Las páginas coinciden en tres fuentes secundarias: "thought-mass" p. 52, "open net" p. 57, "unformed…" p. 76 y "unnamed entities" p. 79 (literariness.org y Taverniers citan la ed. de 1963; steinea.ca, la de 1961). Solo el blog de Turku da otras ("thought-mass" en la p. 32 y "open net" en las pp. 35–36), sin decir la edición.
  - No abrí el texto original.

#### Hjelmslev, Louis ([1961]). Conferencia en inglés sobre forma, sustancia y purport (Biblioteca Real Danesa, "Hjelmslev lecture, [1961] 052-0030").
- Datos: manuscrito transcrito con reconocimiento óptico de caracteres en *Louis Hjelmslev og hans kreds*: https://tekster.kb.dk/text/lh-texts-kapsel_052-shoot-workidacc-1992_0005_052_1961_0030.pdf. No da el lugar de la conferencia.
- Qué dice: "The purport is, then. In the general sense, the meaning involved in any statement"; "The substance is (as you will remember) the purport as far as it is subjected to a form."
- Dónde surgió: hiperesfera-investigacion.md §12, segunda pasada (17 dic), como sustituto del libro que no se pudo abrir.
- Para qué en el MGT: confirma con palabras del propio Hjelmslev que la sustancia es purport con forma y que el purport, solo, no tiene forma. Es la base del mapeo fondo ~ purport.
- Estado: verificado en el original (escaneo con OCR, con errores menores). Releí las dos citas.

#### Peirce, Charles S. (c. 1867–1911). Teoría del signo: representamen, objeto e interpretante. Fuente usada: Atkin, A., "Peirce's Theory of Signs", *Stanford Encyclopedia of Philosophy*.
- Datos: entrada de Albert Atkin, publicada el 13 oct 2006 y revisada el 15 nov 2010; el proyecto usa la edición de otoño de 2011: https://plato.stanford.edu/archives/fall2011/entries/peirce-semiotics/
- Qué dice:
  - El signo tiene tres partes. El vehículo del signo (representamen) es "that element of the sign responsible for signification"; "the object determines the sign"; "a sign signifies only in being interpreted".
  - Objeto inmediato ("what we, at any time, suppose the object to be") y dinámico ("the object as it really is").
  - Interpretante inmediato ("Quality of the Impression that a sign is fit to produce"), dinámico ("whatever interpretation any mind actually makes") y final ("that which would finally be decided to be the true interpretation").
- Dónde surgió:
  - Dan, 17 dic 00:13Z (6:13 PM del 16): "el foco primario sería el objeto, que representamos con una forma, el símbolo, y que puede tener un significado… o no?".
  - El agente, a las 00:13:33Z: "eso es Peirce, más que Saussure". A las 00:36:15Z, las tres partes. A las 00:47:36Z: los tres son obligatorios y el interpretante puede ser solo potencial. A las 01:06:35Z, el mapeo: representamen = 0, ∞, 1, i; objeto = foco primario sin nombre; interpretante = significado.
  - Dan, 01:22Z: poner representamen, objeto e interpretante en la herramienta.
  - El 17 dic a las 04:11Z (10:11 PM del 16): campo "Forma" = representamen; se propone llamarlo "Símbolo".
  - Archivos: MGT.md, hipótesis "Semiótica según Peirce (16 dic, 6:13 PM)" y "Dos tríadas (10:35 PM)"; hiperesfera-investigacion.md §5. En artefactos/hiperesfera/index.html, cada fila tiene símbolo (representamen), una marca del foco (objeto) y "significado" (interpretante, opcional).
- Para qué en el MGT: es la base de la fila: el símbolo es el representamen, el foco primario el objeto y el significado el interpretante. De aquí salen la capa semiótica (símbolo, objeto, significado) y el mapeo foco ~ objeto dinámico.
- Estado: verificado en fuente secundaria (SEP, Atkin), que releí. Sobre la frase del agente de que el interpretante "puede ser solo potencial": la SEP dice que el inmediato es potencial (lo que el signo "is fit to produce"), el dinámico es real y el final, hipotético. Sobre "los tres son obligatorios": la SEP solo dice "a sign signifies only in being interpreted". La SEP nombra "representamen" entre los términos de Peirce para el vehículo del signo ("Peirce uses numerous terms for the signifying element including 'sign', 'representamen', 'representation', and 'ground'", §1.1) y prefiere "sign-vehicle"; no lo verifiqué en los *Collected Papers*.

#### Peirce, Charles S. Ícono, índice y símbolo (el "0" como símbolo; la impresión como índice).
- Datos: la misma entrada de la SEP (Atkin, 2006/2010).
- Qué dice: el ícono se funda en "a mere community in some quality", el índice en "a correspondence in fact" y el símbolo en "some convention, habit, or social rule or law that connects it with its object".
- Dónde surgió: conversación, 17 dic 00:36:15Z: "el '0' es un símbolo en su sentido estricto, porque representa por convención y no por parecido". modelo/versiones/v0.5.md, "Enfocar, desenfocar e impresión": la piedra que se imprime en el lodo es "el índice de Peirce"; "Una impresión no necesita lector". En hiperesfera-investigacion.md §5, la forma matemática es "un ícono de relaciones".
- Para qué en el MGT: da nombre a las tres maneras en que una forma representa a su foco. La "impresión" de v0.5 (IS-04 en MGT.md) es un índice. Así se justifica llamar "Símbolo" al campo.
- Estado: verificado en fuente secundaria (SEP, Atkin).

#### Peirce, Charles S. (1867; 1897). "On a New List of Categories" y "The Logic of Relatives" (*The Monist* 7: 161–217): categorías y tesis de reducción.
- Datos: según Wikipedia, "Categories (Peirce)", https://en.wikipedia.org/wiki/Categories_(Peirce), la *New List* se presentó el 14 may 1867 y la tesis de reducción está en "The Logic of Relatives", *The Monist*, vol. 7, 1897, pp. 161–217, p. 183. Burch (1991), *A Peircean Reduction Thesis*, la demuestra.
- Qué dice: primeridad, segundidad y terceridad; "genuinely triadic relations cannot be completely analyzed in terms of monadic and dyadic predicates".
- Dónde surgió: conversación, 16 dic 18:37Z, punto 16: "las tríadas de Peirce". preguntas.md Q20, "Otras estructuras de interdependencia". pruebas/candidatos.md, "Estructuras de interdependencia". los hilos: "Peirce tesis de reducción".
- Para qué en el MGT: es candidata a una interdependencia de tres que no se reduce a dualidades (Q20), y conecta con las "dos tríadas" de Dan.
- Estado: verificado en fuente secundaria (Wikipedia), igual que en preguntas.md, que cita "el resumen de Wikipedia". No abrí *The Monist* 1897.

#### Peirce, Charles S. (1906). "PAP" (*Prolegomena for an Apology to Pragmatism*), en *The New Elements of Mathematics*, vol. 4, p. 314.
- Datos: el archivo no da fuente. La encontré en Stjernfelt, F. (2019), "Dimensions of Peircean diagrammaticality", *Semiotica* 228: 301–331: https://vbn.aau.dk/ws/files/338024342/_16133692_Semiotica_Dimensions_of_Peircean_diagrammaticality.pdf. Stjernfelt cita "PAP", 1906, NEM 4: 314.
- Qué dice: "All necessary reasoning is diagrammatic; and the assurance furnished by all other reasoning must be based upon necessary reasoning."
- Dónde surgió: hiperesfera-investigacion.md §5, marcado como "Verificado (Peirce)", sin URL.
- Para qué en el MGT: muestra la forma matemática como ícono de relaciones, un puente entre la capa semiótica y la matemática.
- Estado: verificado en fuente secundaria (Stjernfelt 2019, *Semiotica*). El archivo lo marca verificado pero no dice dónde.

#### Peirce, Charles S. (1898). La "nada germinal", el "pure zero" (CP 6.217).
- Datos: *Collected Papers* 6.217, de 1898, citado en la lista Peirce-L (mensaje de Jon Alan Schmidt): https://mail-archive.com/peirce-l@list.iu.edu/msg00560.html. Es metafísica de Peirce; lo incluyo porque es Peirce y nombra el cero, pero roza la filosofía general.
- Qué dice: "We start, then, with nothing, pure zero. But this is not the nothing of negation"; "this pure zero is the nothing of not having been born"; "It is the germinal nothing, in which the whole universe is involved or foreshadowed."
- Dónde surgió: consideraciones.md, tabla "Precedentes del fondo sin forma" (16 dic) y "Qué pasó con estas teorías al formalizarse" (su continuo según Zalamea, F. Vargas y los gráficos existenciales, que son materia de lógica y matemáticas); preguntas.md Q18; correspondencias/resumen.md punto 11; conversación, 16 dic 00:51Z.
- Para qué en el MGT: es el precedente más cercano al "0 potencial" de Dan, con la diferencia de que Peirce lo pone como fondo.
- Estado: verificado en fuente secundaria (Peirce-L), igual que en el archivo: "Solo lo leí citado, no en el texto original". El post no dice de qué serie de conferencias es.

#### Frege, Gottlob (1892). "Über Sinn und Bedeutung".
- Datos: *Zeitschrift für Philosophie und philosophische Kritik* 100 (1): 25–50, según PhilArchive: https://dc2.philarchive.org/rec/FREBSU. El proyecto usa una traducción inglesa ("On Sense and Reference", de Wikisource, CC BY-SA 3.0, sin traductor indicado) alojada en archive.org: https://ia803206.us.archive.org/10/items/OnSenseAndReference/Frege%20-%20On%20Sense%20and%20Reference.pdf
- Qué dice: "a = a and a = b are obviously statements of differing cognitive value". Las medianas de un triángulo, "the lines connecting the vertices of a triangle with the midpoints of the opposite sides", se cortan en un mismo punto presentado de dos maneras; "the difference between the signs corresponds to a difference in the mode of presentation".
- Dónde surgió: hiperesfera-investigacion.md §2, "Igualdad en dos niveles", y §7. Conversación, 17 dic 04:16Z, punto 2: "existe desde Frege (1892), con su 'sentido y referencia'".
- Para qué en el MGT: la referencia es el foco y el sentido la forma. Es el antecedente directo de "mismo foco, distinta forma" (0⁺ = 0⁻) y de la igualdad en dos niveles (= en el foco, ≠ en la forma; el ámbar como dos respuestas de sí o no).
- Estado: verificado en una traducción inglesa (archive.org); releí las tres citas. Los datos del original los confirmé en PhilArchive. No abrí el texto alemán.

#### Goguen, Joseph (1999). "An Introduction to Algebraic Semiotics, with Application to User Interface Design".
- Datos: en C. L. Nehaniv (ed.), *Computation for Metaphors, Analogy, and Agents* (CMAA 1998), Lecture Notes in Computer Science 1562, Springer, Berlín y Heidelberg, 1999. DOI: 10.1007/3-540-48834-0_15. El proyecto usa la página "Semiotic Morphisms" de Goguen (1996, revisada en 2000, 2001 y 2004), §3.1, "The Quality of Semiotic Morphisms": https://cseweb.ucsd.edu/~goguen/papers/sm/node5.html
- Qué dice: un morfismo semiótico traduce un sistema de signos a otro. Puede ser parcial: "we must allow all these maps to be partial". Debe preservar tanto como pueda de la estructura: tipos (sorts), constructores y axiomas. Según experimentos, "preserving levels is more important than preserving priorities, which is more important than preserving attributes". La definición formal está en la Definición 2 del artículo de 1999.
- Dónde surgió: hiperesfera-investigacion.md §5. Mapeo propuesto: isología ~ morfismo semiótico.
- Para qué en el MGT: es lo más cercano a las relaciones entre forma semiótica y forma matemática. Los morfismos parciales miden qué se pierde al pasar de un sistema a otro, que es la regla del MGT de registrar la información perdida.
- Estado: verificado (página de Goguen; datos de la editorial en Springer). No abrí el capítulo de 1999 ni su Definición 2.

#### Goguen, Joseph, y Rod Burstall (1992). "Institutions: Abstract Model Theory for Specification and Programming".
- Datos: *Journal of the ACM* 39 (1), enero de 1992, pp. 95–146, según la página de Goguen: https://cseweb.ucsd.edu/~goguen/projs/inst.html
- Qué dice: notación (signaturas), modelos y una relación de satisfacción; "This condition expresses the invariance of truth under change of notation."
- Dónde surgió: hiperesfera-investigacion.md §5.
- Para qué en el MGT: cambiar de símbolo sin que cambie lo verdadero es una isología entre capas: la forma semiótica cambia y la verdad se conserva.
- Estado: verificado en la página del autor. No abrí el artículo de 1992.

#### Rotman, Brian (1987). *Signifying Nothing: The Semiotics of Zero*.
- Datos: St. Martin's Press, Nueva York, 1987, cap. 2, pp. 27–56. Transcripción en línea: https://web.stanford.edu/class/history34q/readings/Rotman/Rotman_Metasubject.html
- Qué dice: el cero pasa de "a number among numbers" a "a meta-sign initiating the activity of the counting subject".
- Dónde surgió: hiperesfera-investigacion.md §5. Busqué también en Rotman alguien que juntara las tres capas.
- Para qué en el MGT: es una semiótica del 0 como signo y como metasigno, cercana a la forma primaria "0".
- Estado: verificado (transcripción del cap. 2, "Emergence of a Meta-Subject"). Corrección (ya hecha en hiperesfera-investigacion.md el 17 dic; sección 6): el archivo atribuía a esta fuente "sus tres capas (Person, agent, Subject)", pero esa página no las nombra. Las tres capas (Person, Subject, Agent) son de quien hace matemáticas, no del signo, y están en "Toward a Semiotics of Mathematics" (*Semiotica* 72, 1988: 1–35) y en "The Technology of Mathematical Persuasion" (1998): https://web.stanford.edu/class/history34q/readings/Rotman/Rotman_MathPersuasion.html.

#### Derrida, Jacques (1968). "La différance".
- Datos: conferencia de 1968, según el proyecto. Versión usada: "Différance", traducción de Alan Bass, en *Margins of Philosophy*, University of Chicago Press, Chicago, 1982, pp. 3–27: https://web.stanford.edu/class/history34q/readings/Derrida/Differance.html
- Qué dice: "différance is literally neither a word nor a concept"; "there is no name for it at all, not even the name of essence or of Being, not even that of 'différance'" (en el original, "there" va con minúscula, dentro de una frase más larga). El texto discute el signo de Saussure: "in language there are only differences without positive terms"; "The sign, in this sense, is deferred presence".
- Dónde surgió: correspondencias/nagarjuna/sistema.md §4, "Quién más se negó a definirlo sin poner un fondo detrás" (16 dic); consideraciones.md (corrección del 16 dic); conversación, 16 dic 18:07Z; los hilos.
- Para qué en el MGT: es un precedente de no nombrar el fondo sin poner un fondo detrás. Viene de la teoría del signo: la diferencia antes que el término. Apoya la regla de Dan de escribir el fondo con símbolos y no con un nombre.
- Estado: verificado en la traducción de Bass (1982); releí las citas. No verifiqué la fecha ni el lugar de 1968 ni el original francés.

#### Etymonline (s. f.). "formalize" (origen de "forma" / "formal").
- Datos: https://www.etymonline.com/word/formalize (el archivo cita https://www.etymonline.com/es/word/formalize).
- Qué dice: "formalize" viene de *formal* + *-ize*; *formal*, del latín *formalis*, y este de *forma* ("a form, figure, shape"). Sentidos: 1590s, "give an appearance of being to"; 1640s, "reduce to form"; 1855, "render formal".
- Dónde surgió: consideraciones.md, "Qué pasó con estas teorías al formalizarse" (16 dic). Dan: "al formalizarlo se conforma una forma no? Por eso 'formalizar'."
- Para qué en el MGT: muestra que formalizar es dar forma, y por eso formalizar el fondo lo desvirtúa.
- Estado: verificado (página de Etymonline). Matiz: el archivo dice "*formalize*, desde 1590, y 'dar forma', desde 1640". Etymonline da los años 1590 con el sentido "dar apariencia de ser", y los 1640 con "reducir a forma".

#### Varios (rūpa, eidos, morphé): la palabra "forma" en otras tradiciones.
- Datos: sin obra ni edición.
- Qué dice: "forma" es mucho más antigua que Hjelmslev: rūpa en el budismo y en Nāgārjuna, eidos en Platón y morphé en Aristóteles. En semiótica, "forma" tiene el sentido técnico de Hjelmslev.
- Dónde surgió: Dan, 17 dic 04:35Z (10:35 PM del 16), punto 17: "La palabra forma es mucho más antigua. Desde Nagarjuna ya hablaba de formas… Y Platón del mundo de las formas". Respuesta del agente, 04:36:25Z: "Conviene decir de quién tomamos cada término".
- Para qué en el MGT: la regla de usar las definiciones originales obliga a decir de qué autor viene cada "forma". Es el motivo de llamar "Símbolo" al campo de la fila.
- Estado: solo mencionado. Platón, Aristóteles y Nāgārjuna están en Filosofía.

## 4. Lógica

### 2. Álgebra de la lógica

#### Boole (1847). *The Mathematical Analysis of Logic*.
- Datos: Cambridge, 1847. El archivo no da edición ni URL del original; cita la SEP, "George Boole" (https://plato.stanford.edu/entries/boole/) y "The Algebra of Logic Tradition" (https://plato.stanford.edu/entries/algebra-logic-tradition/).
- Qué dice: "the class not-X will be determined by the symbol 1-x"; el producto xy es la intersección; la ley del índice, xⁿ = x; x + y solo para clases disjuntas.
- Dónde surgió: logica/sistema.md, secciones 1 y 10 (15–16 dic); operadores/negacion.md, conjuncion.md, disyuncion.md, disyuncion-exclusiva.md, union.md, interseccion.md (16 dic); la precisión de 1847 frente a 1854 está en operadores/resumen.md, "Hallazgos".
- Para qué en el MGT: el foco de la lógica de dos valores (0 y 1); cada conectiva como transformación aritmética; la definición original más estrecha que la vigente (patrón 2 de operadores/resumen.md).
- Estado: verificado en fuente secundaria (SEP, "George Boole" y "The Algebra of Logic Tradition").

#### Boole (1854). *An Investigation of the Laws of Thought*.
- Datos: Project Gutenberg: https://www.gutenberg.org/files/15114/15114-pdf.pdf
- Qué dice: x² = x (ley que sustituye a la del índice); "imply that those classes are quite distinct, so that no member of one is found in another" (cap. II); el universo de discurso.
- Dónde surgió: operadores/union.md e interseccion.md (16 dic); matematica/conjuntos.md, universo de discurso; conversación, 17 dic 00:13Z ("Boole usaba justo 1 y 0 para verdadero y falso").
- Para qué en el MGT: la unión de Boole no pierde "si estaba en los dos"; la magnitud como verdadero o falso (MGT.md, hipótesis del 16 dic).
- Estado: verificado (original en Gutenberg, cap. II, según union.md).

#### De Morgan (1846). Universo de discurso; leyes de De Morgan.
- Datos: el archivo no da la obra. Fuente: OEIS Wiki, "Universe of discourse" (https://oeis.org/wiki/Universe_of_discourse).
- Qué dice: el complemento de A solo existe dentro de un universo dado. Las leyes ¬(A ∧ B) ≡ ¬A ∨ ¬B y su dual se usan sin fecha.
- Dónde surgió: matematica/conjuntos.md, sección 1; logica/sistema.md, secciones 10 y 11; operadores/disyuncion.md, sección 5 ("autoría y año no verificados aquí").
- Para qué en el MGT: H14 (dentro de qué se distingue); las dualidades ∧/∨ que definen los axiomas.
- Estado: universo de discurso verificado en fuente secundaria (OEIS Wiki). Autoría y año de las leyes: no verificados (lo dice el propio archivo).

#### Jevons (1864). *Pure Logic*; carta a Boole (1863).
- Datos: sin edición ni URL; fuente: SEP, "The Algebra of Logic Tradition".
- Qué dice: "addition [...] should be replaced by the more natural 'inclusive or' (or 'union')"; Boole lo rechaza.
- Dónde surgió: logica/sistema.md, sección 10; operadores/disyuncion.md y union.md; consideraciones.md, PR-2 (precisión del 16 dic).
- Para qué en el MGT: la unión que pierde el origen es la de Jevons, no la de Boole.
- Estado: verificado en fuente secundaria (SEP).

#### Peirce (1870, 1880, 1885). DNLR (1870); "On the Algebra of Logic" (1880 y 1885).
- Datos: 1880: https://www.unav.es/gep/OnTheAlgebraOfLogicCSP1880.pdf ; 1885 y 1870 por la SEP, "Peirce's Deductive Logic" (https://plato.stanford.edu/entries/peirce-logic/). El archivo no da la revista (American Journal of Mathematics) ni volúmenes.
- Qué dice: 1880, la subsunción (no la igualdad) como relación primitiva, transitiva, y A = B como A < B y B < A; 1885, ∀ como producto Π y ∃ como suma Σ.
- Dónde surgió: logica/sistema.md, sección 10 (cuantificadores); operadores/inclusion.md y orden.md (16 dic).
- Para qué en el MGT: isología de un solo sentido (⊆, ≤); los cuantificadores como forma de Q12.
- Estado: 1880 verificado (original en la Universidad de Navarra, cap. I y II, según orden.md); 1870 y 1885 verificados en fuente secundaria (SEP).

#### Peirce (1878–1903). Abducción.
- Datos: sin obra concreta.
- Qué dice: la inferencia de lo observado a la hipótesis que lo explicaría.
- Dónde surgió: logica/sistema.md, secciones 1 y 4.
- Para qué en el MGT: reformar; la forma inicial como hipótesis del método de Dan; la ingeniería inversa de IN-02.
- Estado: solo mencionado.

#### Peirce (sin año). Gráficos existenciales.
- Datos: sin obra; consideraciones.md, "Qué pasó con estas teorías al formalizarse".
- Qué dice: la hoja en blanco vale "verdad".
- Dónde surgió: consideraciones.md (16 dic).
- Para qué en el MGT: lo que se formalizó de la nada germinal de Peirce no fue la nada sino la hoja; precedente del estado no marcado.
- Estado: solo mencionado.

#### Schröder (1890). *Vorlesungen über die Algebra der Logik*, vol. 1.
- Datos: sin URL; vía Miller (que cita a Cajori) y la SEP, "The Algebra of Logic Tradition".
- Qué dice: signos para "subordinado" y "supraordinado"; la inclusión como primitiva. Stone (1938) dice que ya conocía la suma del anillo booleano.
- Dónde surgió: operadores/inclusion.md; logica/sistema.md, secciones 10 y 11; disyuncion-exclusiva.md.
- Para qué en el MGT: historia de ⊆ y de ⊕.
- Estado: verificado en fuente secundaria (Miller; SEP; Stone 1938).

#### Daniell, Bernstein y Zhegalkin (Gégalkine) (sin año). La suma del anillo booleano.
- Datos: sin obras; los nombra Stone (1938).
- Qué dice: conocían, de varias formas, la operación que Stone tomó como suma del anillo.
- Dónde surgió: operadores/disyuncion-exclusiva.md; logica/sistema.md, secciones 10 y 11 (corrección del 16 dic).
- Para qué en el MGT: no atribuir la suma a Stone.
- Estado: solo mencionado (el archivo dice "fechas no verificadas"; la atribución sí está en Stone 1938).

#### Stone (1936). "The theory of representations for Boolean algebras".
- Datos: M. H. Stone, *Transactions of the American Mathematical Society* 40 (1936): 37–111; DOI 10.1090/S0002-9947-1936-1501865-8; https://www.ams.org/journals/tran/1936-040-01/S0002-9947-1936-1501865-8 . Texto leído en escaneo OCR: https://scispace.com/pdf/the-theory-of-representations-for-boolean-algebras-4nn8379hpy.pdf
- Qué dice: "Boolean algebras are identical with those rings with unit in which every element is idempotent" (p. 38); la suma del anillo corresponde a "the union (modulo 2), or symmetric difference" y el producto a la intersección (p. 38); a + b = ab′ ∨ a′b (Teorema 2); en todo anillo booleano "a+a = 0, a = −a" (Teorema 1, p. 39).
- Dónde surgió: logica/sistema.md, secciones 10 y 11; operadores/disyuncion-exclusiva.md.
- Para qué en el MGT: ⊕ como suma módulo 2; en el anillo booleano x + x = 0 y −x = x: positivo y negativo coinciden.
- Estado: verificado (original leído en escaneo OCR, 17 dic; ficha en la AMS). Las páginas vienen de los encabezados del OCR y pueden variar en uno.

#### Stone (1938). "The representation of Boolean algebras".
- Datos: *Bull. AMS* 44 (1938); https://www.ams.org/bull/1938-44-12/S0002-9904-1938-06871-1/S0002-9904-1938-06871-1.pdf
- Qué dice: "one may take the logical product as ring product, and the operation of forming the 'symmetric difference' or 'complete disjunction' as ring addition"; atribuye la suma a Schröder, Daniell, Bernstein y Zhegalkin.
- Dónde surgió: logica/sistema.md, "Fuentes de las precisiones (16 dic)"; disyuncion-exclusiva.md.
- Para qué en el MGT: corregir la autoría de la suma del anillo.
- Estado: verificado (original en la AMS, según el archivo).

#### Ellerman, D. (2010; 2013; 2021–2022). Lógica de particiones; "Introduction to Logical Entropy and its Relationship to Shannon Entropy".
- Datos: "The Logic of Partitions: Introduction to the Dual of the Logic of Subsets", *The Review of Symbolic Logic* 3(2) (2010): 287–350, DOI 10.1017/S1755020310000018. "An introduction to logical entropy and its relation to Shannon entropy", *International Journal of Semantic Computing* 7(2) (2013): 121–145 (PhilArchive). "Introduction to Logical Entropy and its Relationship to Shannon Entropy", arXiv 2112.01966 (3 dic 2021); *4open* 5 (2022), art. 1, DOI 10.1051/fopen/2021004.
- Qué dice: particiones y subconjuntos son "mathematically dual concepts"; la información se mide por distinciones (pares de elementos en bloques distintos); en el orden de refinamiento la cima es la partición discreta (bloques de un elemento) y el fondo, la indiscreta o "blob" (un solo bloque), cuya entropía lógica es 0. Lectura del MGT, no de Ellerman: enfocar = refinar (separar en grupos que se distinguen); desenfocar = juntar; desenfoque total = un solo grupo.
- Dónde surgió: versiones/v0.5.md ("Formalización", "Qué es nuevo y qué no", "Lecturas, en orden"); archivo/contexto.md, línea 30.
- Para qué en el MGT: precedente formal de enfocar y desenfocar como partición.
- Estado: verificado (fichas de Cambridge, PhilArchive, arXiv y 4open; texto de arXiv leído en ar5iv, 17 dic).

---

### 3. Lógica antigua y medieval (como definición de conectivas)

#### Aristóteles (s. IV a. C.). *Metafísica* Γ.7, 1011b25.
- Datos: sin edición.
- Qué dice: una negación es verdadera si dice de lo que no es que no es; afirmación y negación son un par contradictorio.
- Dónde surgió: operadores/negacion.md, sección 1 (16 dic).
- Para qué en el MGT: la definición original de ¬.
- Estado: verificado en fuente secundaria (SEP, "Ancient Logic", según el archivo).

#### Estoicos (s. III a. C.), en Sexto Empírico (*M* 8.89, 8.103) y Diógenes Laercio VII.
- Datos: SEP, "Ancient Logic": https://plato.stanford.edu/ENTRIES/logic-ancient/
- Qué dice: la negación es una partícula antepuesta que gobierna toda la proposición; la conjunción "tanto … como …"; la disyunción exclusiva y no veritativo-funcional.
- Dónde surgió: operadores/negacion.md, conjuncion.md, disyuncion.md, disyuncion-exclusiva.md.
- Para qué en el MGT: la definición original de ¬, ∧, ∨ y ⊕; la disyunción original era exclusiva (patrón 2).
- Estado: verificado en fuente secundaria (SEP).

#### Filón el Dialéctico (sin fecha), en Sexto Empírico, *Contra los lógicos* 2.113–114.
- Datos: SEP, "Dialectical School": https://plato.stanford.edu/entries/dialectical-school/
- Qué dice: "a conditional is false when and only when its antecedent is true and its consequent false".
- Dónde surgió: operadores/condicional.md (16 dic).
- Para qué en el MGT: es la definición vigente de →; tres definiciones rivales del mismo signo (H12, Q17).
- Estado: verificado en fuente secundaria (SEP; el griego de Sexto no se leyó; la fecha de Filón no está verificada).

#### Diodoro Crono (c. 315–284 a. C.), en Sexto Empírico, *Contra los lógicos* 2.115–117.
- Datos: SEP, "Dialectical School".
- Qué dice: el condicional es verdadero si no fue ni es posible que el antecedente sea verdadero y el consecuente falso.
- Dónde surgió: operadores/condicional.md.
- Para qué en el MGT: definición rival del condicional.
- Estado: verificado en fuente secundaria (SEP).

#### Crisipo (c. 280–207 a. C.), en Diógenes Laercio VII.73.
- Datos: SEP, "Ancient Logic".
- Qué dice: el condicional es verdadero cuando lo contradictorio del consecuente es incompatible con el antecedente.
- Dónde surgió: operadores/condicional.md.
- Para qué en el MGT: tercera definición rival del condicional.
- Estado: verificado en fuente secundaria (SEP).

#### Abelardo (s. XII).
- Datos: sin obra; vía IEP, "Propositional Logic".
- Qué dice: parece ser el primero en distinguir con claridad la disyunción exclusiva de la inclusiva.
- Dónde surgió: operadores/disyuncion.md y disyuncion-exclusiva.md.
- Para qué en el MGT: historia de ∨ y ⊕.
- Estado: solo mencionado (el dato viene del IEP).

#### Leibniz (sin año). La ley xx = x; los axiomas del orden (c. 1690).
- Datos: sin obra; vía la SEP y la Encyclopedia of Mathematics, "Partially ordered set".
- Qué dice: xx = x antes de Boole; habría considerado los axiomas del orden hacia 1690.
- Dónde surgió: operadores/conjuncion.md; operadores/orden.md ("no lo verifiqué en la fuente primaria").
- Para qué en el MGT: antecedente de la idempotencia.
- Estado: solo mencionado.

#### Gergonne (1816–1817). "Variétés. Essai de dialectique rationnelle".
- Datos: *Annales de mathématiques pures et appliquées* 7: 189–228 (Numdam: https://numdam.org/item/AMPA_1816-1817__7__189_0/ ; EuDML: https://eudml.org/doc/79642 ); vía Miller, que cita a Paul Taylor y a Quine.
- Qué dice: la letra C por *contient*, y su conversa.
- Dónde surgió: operadores/inclusion.md.
- Para qué en el MGT: primer signo de inclusión.
- Estado: verificado en fuente secundaria (Miller); título verificado (Numdam, EuDML, 17 dic). El texto no se leyó.

---

### 4. Frege, Peano, Russell y la notación

#### Frege (1879). *Begriffsschrift*.
- Datos: facsímil de la Universidad de Göttingen: https://gdz.sub.uni-goettingen.de/download/pdf/PPN538957069/PPN538957069.pdf ; Wikipedia, "Begriffsschrift".
- Qué dice: nueve axiomas con cuatro primitivos (condicional, negación, generalidad, identidad de contenido ≡); reglas: modus ponens y sustitución; el trazo de juicio afirma un contenido; sin él es "una mera combinación de ideas"; no tiene signo para ∃.
- Dónde surgió: logica/sistema.md, secciones 1, 10 y 11; operadores/negacion.md, condicional.md, bicondicional.md, derivabilidad.md, pertenencia.md; dependencias.md; conversación, 16 dic 00:38Z ("Frege los formalizó en 1879").
- Para qué en el MGT: los cuantificadores responden en parte Q12 y H5; la cadena lógica → ZFC; ⊢ como acto de afirmar (H12, Q17).
- Estado: verificado en fuente secundaria (SEP, "Frege's Logic"; Wikipedia). Los archivos dicen "no pude leer el texto" del facsímil. Corregido el 16 dic (tres primitivos y una regla).

#### Frege (1892). "Über Sinn und Bedeutung".
- Datos: traducción inglesa en archive.org: https://ia803206.us.archive.org/10/items/OnSenseAndReference/Frege%20-%20On%20Sense%20and%20Reference.pdf
- Qué dice: "a = a and a = b are obviously statements of differing cognitive value".
- Dónde surgió: matematica/hiperesfera-investigacion.md, sección 2; conversación, 17 dic 04:16Z.
- Para qué en el MGT: la igualdad en dos niveles (mismo foco, distinta forma); el ámbar de la hiperesfera.
- Estado: verificado (traducción en archive.org, según el archivo).

#### Frege (1893). *Grundgesetze der Arithmetik*.
- Datos: *Grundgesetze der Arithmetik, begriffsschriftlich abgeleitet*, vol. I, Jena: Hermann Pohle, 1893; escaneo: https://dn760001.eu.archive.org/0/items/bub_gb_LZ5tAAAAMAAJ/bub_gb_LZ5tAAAAMAAJ.pdf . La misma distinción, antes, en "Über Begriff und Gegenstand", *Vierteljahrsschrift für wissenschaftliche Philosophie* 16(2) (1892): 192–205 (https://philarchive.org/archive/FREBBU-2 ).
- Qué dice: lo que Dedekind llama "parte de un sistema" es "die Unterordnung eines Begriffes unter einen Begriff oder das Fallen eines Gegenstandes unter einen Begriff, Fälle, zwischen denen er ebensowenig wie Schröder unterscheidet". Es decir: caer un objeto bajo un concepto (∈) frente a subordinarse un concepto a otro (⊆).
- Dónde surgió: operadores/pertenencia.md ("No lo leí en Frege").
- Para qué en el MGT: historia de ∈ frente a ⊆.
- Estado: verificado (escaneo OCR del original leído, 17 dic; página no fijada). En 1892, verificado en el original (PhilArchive).

#### Peano (1889). *Arithmetices principia, nova methodo exposita*.
- Datos: archive.org: https://archive.org/details/arithmeticespri00peangoog
- Qué dice: "Signum ε significat est. Ita a ε b legitur a est quoddam b"; a Ɔ b; a ∩ b, "sive ab"; ∪ leído "vel"; los axiomas empiezan en 1, no en 0.
- Dónde surgió: operadores/pertenencia.md, inclusion.md, union.md, interseccion.md; preguntas.md, Q19 ("El MGT completo de Peano"); matematica/conjuntos.md, sección 8; conversación, 16 dic 05:09Z (corrección: "Peano empezaba en 1, no en 0") y 04:53Z ("la ε viene del latín est, no del griego").
- Para qué en el MGT: ∈ como "es" (isología de un sentido); el foco es la unidad; el primer número como forma sin camino; la dualidad de foco primero/siguiente.
- Estado: verificado (facsímil y OCR en archive.org, según los archivos); que 1889 empieza en 1 también por la Encyclopedia of Mathematics, "Peano axioms". El origen griego de ε: no verificado (lo dice el archivo).

#### Peano (1888). *Calcolo geometrico*.
- Datos: sin URL; vía Cajori, vol. 2, p. 298, citado por Miller.
- Qué dice: los signos ∪ y ∩.
- Dónde surgió: operadores/union.md e interseccion.md.
- Para qué en el MGT: origen de los signos.
- Estado: verificado en fuente secundaria (Miller).

#### Peano (1897, 1898, 1908). *Formulario*.
- Datos: sin edición; vía Miller y Elkind y Zach (2023).
- Qué dice: ∃ como E invertida (1897); ~ para la negación (1897); la C invertida cambiada por ⊃ (1898); el signo grande de unión (tomo V, 1908); el 0 aparece en el *Formulario*.
- Dónde surgió: logica/sistema.md, sección 10; operadores/negacion.md, condicional.md, union.md; matematica/conjuntos.md, sección 8.
- Para qué en el MGT: historia de los signos.
- Estado: verificado en fuente secundaria (Miller; Elkind y Zach).

#### Russell (1901). La paradoja; carta a Frege del 16 de junio de 1902.
- Datos: SEP, "Russell's Paradox": https://plato.stanford.edu/entries/russell-paradox/
- Qué dice: el conjunto de los conjuntos que no se contienen a sí mismos se contiene si y solo si no se contiene.
- Dónde surgió: logica/sistema.md, sección 5; matematica/conjuntos.md, secciones 4 y 8; preguntas.md, Q18; conversación, 16 dic 04:53Z y 05:07Z.
- Para qué en el MGT: G4 (autorreferencia); Q18: si enfocar es separar, necesita un universo; el fondo no puede ser un conjunto.
- Estado: verificado en fuente secundaria (SEP).

#### Russell (1903). *The Principles of Mathematics*, §21.
- Datos: Cambridge University Press, 1903 (vol. 1, confirmado en la bibliografía de la SEP, "Zermelo's Axiomatization"); https://fair-use.org/bertrand-russell/the-principles-of-mathematics/s21
- Qué dice: distinguir ∈ de la relación entre clases "se debe a Peano"; ∈ no es transitiva. Sección 5 de logica/sistema.md: la teoría de tipos.
- Dónde surgió: operadores/pertenencia.md e inclusion.md; logica/sistema.md, sección 5.
- Para qué en el MGT: historia de ∈; prohibir que una forma se contenga a sí misma.
- Estado: verificado (texto en fair-use.org, según el archivo; datos editoriales en la SEP).

#### Russell (1906). "The Theory of Implication".
- Datos: sin revista; vía Elkind y Zach (2023).
- Qué dice: el primer uso publicado de ∨ para la disyunción (en manuscritos de Russell y de Whitehead desde 1903).
- Dónde surgió: operadores/disyuncion.md.
- Para qué en el MGT: origen del signo ∨.
- Estado: verificado en fuente secundaria (Elkind y Zach 2023).

#### Russell (1908). "Mathematical logic as based on the theory of types". Teoría de tipos ramificada.
- Datos: *American Journal of Mathematics* 30: 222–262 (bibliografía de la SEP, "Type Theory": https://plato.stanford.edu/entries/type-theory/ ).
- Qué dice: tipos para evitar las paradojas de autorreferencia; la jerarquía ramificada responde a "the apparent circularity of such impredicative definitions" (SEP). Los nombres "ramificada" y "simple" son posteriores (Chwistek 1921, Ramsey 1931; SEP, "Principia Mathematica").
- Dónde surgió: logica/sistema.md, sección 5.
- Para qué en el MGT: G4; prohibir que una forma se contenga a sí misma.
- Estado: verificado en fuente secundaria (SEP, "Type Theory", 17 dic). El original no se leyó.

#### Whitehead y Russell (1910). *Principia Mathematica*, vol. I.
- Datos: Project Gutenberg: https://gutenberg.org/cache/epub/78050/pg78050-images.html ; SEP, "The Notation in Principia Mathematica".
- Qué dice: "the proposition asserting p and q conjunctively"; "p implica q" es ¬p ∨ q, la implicación material; "Two propositions p and q are said to be 'equivalent' when p implies q and q implies p"; "The sign ⊢, called the 'assertion-sign', means that what follows is asserted"; disyunción y negación primitivas.
- Dónde surgió: operadores/conjuncion.md, disyuncion.md, condicional.md, bicondicional.md, derivabilidad.md.
- Para qué en el MGT: las definiciones de las conectivas y de ⊢ con sus signos.
- Estado: verificado (introducción leída en Gutenberg, con los símbolos perdidos en la copia, según los archivos).

#### Hilbert (1922). Primer uso de →.
- Datos: sin obra; vía Miller.
- Qué dice: primer uso del signo → (según Miller).
- Dónde surgió: operadores/condicional.md.
- Para qué en el MGT: origen del signo.
- Estado: verificado en fuente secundaria (Miller).

#### Hilbert y Ackermann (1928). [*Grundzüge der theoretischen Logik*].
- Datos: el archivo no da el título; vía la SEP, "The Development of Proof Theory".
- Qué dice: el archivo no cita su contenido.
- Dónde surgió: operadores/derivabilidad.md, Fuentes.
- Para qué en el MGT: historia de la derivabilidad.
- Estado: solo mencionado.

#### Becker (1933). *Die Aristotelische Theorie der Möglichkeitsschlüsse*.
- Datos: sin edición; vía Miller.
- Qué dice: primer uso del signo ↔.
- Dónde surgió: operadores/bicondicional.md.
- Para qué en el MGT: el igual que se calcula (↔) frente al que se afirma (≡) (H4).
- Estado: verificado en fuente secundaria (Miller).

#### Post (1921) y Wittgenstein, *Tractatus* (1921). Tablas de verdad.
- Datos: sin obra de Post; vía IEP, "Propositional Logic".
- Qué dice: volvieron de uso común las tablas de verdad de ¬, → y ↔.
- Dónde surgió: operadores/negacion.md, condicional.md, bicondicional.md.
- Para qué en el MGT: la definición vigente de las conectivas.
- Estado: verificado en fuente secundaria (IEP). (Las citas de *Tractatus* 6.522, 6.54 y 7 de consideraciones.md y nagarjuna/sistema.md son filosofía y quedan fuera de este campo.)

#### Quine (1951). [*Mathematical Logic*, ed. revisada].
- Datos: el archivo no da el título; vía Franks.
- Qué dice: mantuvo ⊢ porque el sentido de Frege, "algo oscuro", estaba "bastante cerca" de la derivabilidad formal.
- Dónde surgió: operadores/derivabilidad.md.
- Para qué en el MGT: el cambio de ⊢ de afirmar a derivar.
- Estado: verificado en fuente secundaria (Franks, https://www3.nd.edu/~cfranks/dt.pdf).

#### Béziau (sin año). "The Adventures of the Turnstile".
- Datos: https://cs.nyu.edu/pipermail/fom/2017-January/020236.html y https://www.uni-log.org/ULS6-turnstile.html
- Qué dice: el significado moderno de ⊢ es "muy distinto" del de Frege.
- Dónde surgió: operadores/derivabilidad.md.
- Para qué en el MGT: igual que Quine.
- Estado: verificado (mensaje en FOM y página de UNILOG, según el archivo).

#### Franks (sin año). Sobre el teorema de la deducción y el origen de ⊢.
- Datos: https://www3.nd.edu/~cfranks/dt.pdf
- Qué dice: el trazo simple para derivabilidad y el doble (⊨) para consecuencia semántica.
- Dónde surgió: operadores/derivabilidad.md.
- Para qué en el MGT: fuente de la historia de ⊢ y ⊨ en operadores/derivabilidad.md.
- Estado: verificado (PDF leído, según el archivo).

#### Elkind y Zach (2023). "The Genealogy of '∨'".
- Datos: *Review of Symbolic Logic* (2023); https://www.arxiv.org/pdf/2012.06072
- Qué dice: ∨ viene de manuscritos de Russell y Whitehead (1903) y no del latín *vel*; Peano siempre usó ∪; Peano cambió la C invertida por ⊃.
- Dónde surgió: operadores/disyuncion.md y condicional.md.
- Para qué en el MGT: origen de los signos ∨ y ⊃.
- Estado: verificado (arXiv, según el archivo).

#### Miller (sin año). "Earliest Uses of Symbols of Set Theory and Logic".
- Datos: https://mathshistory.st-andrews.ac.uk/Miller/mathsym/set/
- Qué dice: ∃ de Peano (1897), ∀ de Gentzen (1935), ¬ de Heyting (1930), ∉ de Bourbaki (1939), ↔ de Becker (1933), entre otros.
- Dónde surgió: logica/sistema.md, Fuentes de la sección 10, y casi todos los archivos de operadores.
- Para qué en el MGT: fuente de la historia de los signos en los archivos de operadores.
- Estado: verificado (página leída, según los archivos).

#### Bourbaki (1939, 1954). Signos ∉ y ⇔.
- Datos: sin obra; vía Miller.
- Qué dice: primer uso de ∉ (1939) y de ⇔ (1954), según Miller.
- Dónde surgió: operadores/pertenencia.md y bicondicional.md. (El ∘ de Bourbaki de composicion.md es notación matemática.)
- Para qué en el MGT: origen de los signos.
- Estado: verificado en fuente secundaria (Miller).

---

### 5. Teoría de conjuntos como fundamento

#### Cantor (1883, 1895, 1899; 1890–1891). Ordinales, Absoluto, "Beiträge", argumento diagonal.
- Datos: 1890–1891: "Über eine elementare Frage der Mannigfaltigkeitslehre", *Jahresbericht der DMV* 1, pp. 75–78 (https://math.stonybrook.edu/~tony/archive/336f06/cantor/cantor.html ; https://eudml.org/doc/144383). 1895: "Beiträge zur Begründung der transfiniten Mengenlehre", trad. francesa de Marotte en Wikisource. 1883 y 1899 vía la SEP, "The Early Development of Set Theory", y Wikipedia, "Absolute infinite".
- Qué dice: M, las funciones de [0, 1] en {0, 1}, tiene potencia mayor que el intervalo; la reunión solo de conjuntos disjuntos (1895); lo Absoluto "no admite ningún tipo de determinación"; los ordinales forman "una multiplicidad inconsistente, absolutamente infinita" (1899); la hipótesis del continuo (1878).
- Dónde surgió: operadores/conjunto-potencia.md y union.md; matematica/conjuntos.md, secciones 4, 5 y 8; consideraciones.md, "Precedentes del fondo sin forma"; conversación, 16 dic 00:41Z y 00:45Z.
- Para qué en el MGT: la clase propia como lo más cercano al fondo (H13, Q18); que el ordinal guarda el orden que el cardinal pierde.
- Estado: 1890–1891 y 1895 verificados (traducciones leídas, según los archivos; corregido dos veces el 16 dic); 1883 y 1899 verificados en fuente secundaria (SEP; Wikipedia).

#### Dedekind (1888). *Was sind und was sollen die Zahlen?*
- Datos: trad. de Beman, *Essays on the Theory of Numbers* (1901), Gutenberg: https://www.gutenberg.org/files/21016/21016-pdf.pdf
- Qué dice: "A system A is said to be part of a system S when every element of A is also element of S" (§3); la unión 𝔐 (§8); la Gemeinheit 𝔊, sin sentido sin elementos comunes (§17); la Abbildung como ley (§21, §25); la aritmética desde un primer número y el sucesor.
- Dónde surgió: operadores/inclusion.md, union.md, interseccion.md, composicion.md; matematica/sistema.md; dependencias.md; los hilos ("Dependencias: von Neumann, Grothendieck, Dedekind").
- Para qué en el MGT: definiciones originales de ⊆, ∪, ∩ y ∘; las construcciones históricas como cadenas de MGT.
- Estado: verificado (traducción en Gutenberg, según los archivos).

#### Zermelo (1908). "Untersuchungen über die Grundlagen der Mengenlehre I".
- Datos: *Mathematische Annalen* 65: 261–281 (confirmado en la bibliografía de la SEP, "Zermelo's Axiomatization of Set Theory"); registro https://eudml.org/doc/158344 ; axiomas citados en Wikipedia alemana, "Zermelo-Mengenlehre".
- Qué dice: ε es la relación fundamental y no se define; Axioma III, separación dentro de un conjunto dado; Axioma IV, "Jeder Menge T entspricht eine zweite Menge UT…"; Axioma V, la unión; conjunto nulo (Axioma II).
- Dónde surgió: operadores/pertenencia.md, inclusion.md, union.md, interseccion.md, conjunto-potencia.md; matematica/conjuntos.md, secciones 1, 4 y 8; preguntas.md, Q18; dependencias.md; conversación, 16 dic 05:07Z.
- Para qué en el MGT: enfocar como separar (corrige "pertenecer = enfocar"); Q18, el universo dentro del cual se enfoca.
- Estado: datos verificados en fuente secundaria (SEP, 17 dic); el texto de los axiomas, en fuente secundaria (Wikipedia alemana; los archivos no leyeron el original).

#### Zermelo (1930). "Über Grenzzahlen und Mengenbereiche".
- Datos: *Fundamenta Mathematicae* 16: 29–47 (bibliografía de la SEP).
- Qué dice: el conjunto de las partes "plenamente determinado", según la SEP.
- Dónde surgió: operadores/conjunto-potencia.md.
- Para qué en el MGT: el archivo no lo dice; aparece en operadores/conjunto-potencia.md.
- Estado: verificado en fuente secundaria (SEP, 17 dic).

#### Fraenkel (1922) y Skolem (1922). Reemplazo; ZF y ZFC.
- Datos: Fraenkel, "Zu den Grundlagen der Cantor-Zermeloschen Mengenlehre", *Mathematische Annalen* 86: 230–237. Skolem, "Einige Bemerkungen zur axiomatischen Begründung der Mengenlehre", en las actas del 5º Congreso de Matemáticos Escandinavos (Helsingfors, julio de 1922), publicadas en 1923, pp. 217–232. Ambos según la SEP.
- Qué dice: agregan el axioma de reemplazo; "Formally, ZFC is a one-sorted theory in first-order logic" (Wikipedia, ZFC).
- Dónde surgió: matematica/sistema.md; dependencias.md, "La cadena usual"; conversación, 16 dic 16:43Z y 17:31Z ("ZFC está escrito en lógica").
- Para qué en el MGT: la base común que pidió Dan: lógica → ZFC → números; el círculo entre la lógica y los conjuntos.
- Estado: verificado en fuente secundaria (bibliografía de la SEP, 17 dic; Wikipedia, ZFC, según el archivo).

#### von Neumann (1923). "Zur Einführung der transfiniten Zahlen".
- Datos: *Acta Litterarum ac Scientiarum… Sectio Scientiarum Mathematicarum* (Szeged) 1: 199–208 (bibliografía de la SEP).
- Qué dice: cada ordinal es el conjunto de los anteriores: 0 = ∅, 1 = {∅}, ω.
- Dónde surgió: matematica/conjuntos.md, secciones 1, 5 y 8; dependencias.md; conversación, 16 dic 00:19Z ("la unidad es la primera forma que envuelve al fondo").
- Para qué en el MGT: candidato a forma más pura que el número; el ordinal como forma con su camino.
- Estado: verificado en fuente secundaria (SEP, 17 dic).

#### von Neumann (1925), Bernays (1937) y Gödel (1940). Clases propias; NBG.
- Datos: von Neumann, "Eine Axiomatisierung der Mengenlehre", *Journal für die reine und angewandte Mathematik* 154 (1925): 219–240 (EuDML: https://eudml.org/doc/149573 ). Bernays, "A System of Axiomatic Set Theory—Part I", *The Journal of Symbolic Logic* 2(1) (1937): 65–77, DOI 10.2307/2268862. Gödel, *The Consistency of the Axiom of Choice and of the Generalized Continuum-Hypothesis with the Axioms of Set Theory*, Annals of Mathematics Studies 3, Princeton University Press, 1940 (reseña en el JSL).
- Qué dice: V, la colección de todos los conjuntos, solo existe como clase propia: contiene pero no puede ser contenida. Wikipedia: "Von Neumann realized that the paradoxes are caused by permitting these big classes to be members of a class".
- Dónde surgió: matematica/conjuntos.md, secciones 4 y 8; consideraciones.md, "Qué pasó con estas teorías al formalizarse".
- Para qué en el MGT: H13; el Absoluto de Cantor vuelto forma con reglas.
- Estado: datos verificados (EuDML, Cambridge, 17 dic); contenido verificado en fuente secundaria (Wikipedia, "Axiom of limitation of size"). Los originales no se leyeron.

#### Burali-Forti (sin año). Paradoja de los ordinales.
- Datos: sin obra; vía Wikipedia, "Ordinal number".
- Qué dice: el archivo no cita su contenido.
- Dónde surgió: matematica/conjuntos.md, sección 5.
- Para qué en el MGT: el archivo no lo dice; aparece en matematica/conjuntos.md, sección 5.
- Estado: solo mencionado.

#### Kuratowski (1921). Par ordenado.
- Datos: sin obra.
- Qué dice: el archivo solo dice que "coinciden con la definición".
- Dónde surgió: matematica/conjuntos.md, sección 8 ("coinciden con la definición").
- Para qué en el MGT: el archivo no lo dice; aparece en matematica/conjuntos.md, sección 8.
- Estado: solo mencionado.

#### Gödel (1938, 1940) y Cohen (1963). Independencia de la hipótesis del continuo.
- Datos: SEP, "The Continuum Hypothesis"; Wikipedia, "Continuum hypothesis".
- Qué dice: ZFC no decide la hipótesis del continuo (Gödel la muestra consistente, anunciada en 1938, monografía en 1940; Cohen, su negación).
- Dónde surgió: matematica/conjuntos.md, secciones 6 y 8; matematica/sistema.md; operadores/conjunto-potencia.md.
- Para qué en el MGT: S3, los axiomas no deciden todo.
- Estado: verificado en fuente secundaria (SEP; Wikipedia).

#### Banach y Tarski (1924). Paradoja de Banach–Tarski.
- Datos: SEP, "Set Theory".
- Qué dice: con el axioma de elección, una bola se parte en finitas piezas que forman dos bolas iguales.
- Dónde surgió: matematica/conjuntos.md, S4.
- Para qué en el MGT: la elección da formas que no se construyen (S4).
- Estado: verificado en fuente secundaria (SEP).

#### Aczel (1988). Conjuntos sin fundación.
- Datos: sin título en el archivo.
- Qué dice: el archivo solo dice que "coinciden con la definición".
- Dónde surgió: matematica/conjuntos.md, S5 y sección 8.
- Para qué en el MGT: devuelven la autorreferencia que la fundación prohíbe.
- Estado: solo mencionado (el archivo dice "coinciden con la definición" sin citar la obra).

#### Lévy (1960) y Montague. Principios de reflexión.
- Datos: sin títulos; vía Welch y Horsten, "Reflecting on Absolute Infinity" (https://people.maths.bris.ac.uk/~mapdw/AbsInf-submitted.pdf) y la SEP, "Set Theory".
- Qué dice: ninguna fórmula distingue a V de un conjunto V_α.
- Dónde surgió: consideraciones.md, "Qué pasó con estas teorías al formalizarse" (16 dic).
- Para qué en el MGT: lo único que se conservó del fondo de Cantor es la prueba de que ninguna forma lo alcanza.
- Estado: verificado en fuente secundaria (Welch y Horsten; SEP).

---

### 6. Metalógica: completitud, incompletitud, verdad, decidibilidad

#### Gödel (1929/1930). Teorema de completitud.
- Datos: tesis de 1929, publicada en 1930; sin título en los archivos.
- Qué dice: ⊢ y ⊨ coinciden en primer orden.
- Dónde surgió: logica/sistema.md, sección 11; operadores/derivabilidad.md.
- Para qué en el MGT: derivar y valer como dos isologías que coinciden en un terreno.
- Estado: verificado en fuente secundaria (SEP, "Kurt Gödel", según derivabilidad.md).

#### Gödel (1931). "Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I".
- Datos: *Monatshefte für Mathematik und Physik* 38: 173–198; trad. inglesa en van Heijenoort (1967), pp. 596–616 (bibliografía de la SEP, "Gödel's Incompleteness Theorems").
- Qué dice: todo sistema formal consistente que contenga la aritmética tiene verdades que no puede demostrar, y no puede demostrar su propia consistencia.
- Dónde surgió: logica/sistema.md, secciones 6 y 11; preguntas.md, Q13 y Q17; resumen.md, patrón 7; versiones/v0.5.md, "Lawvere y Gödel"; consideraciones.md (problema S1-32); conversación, 16 dic 04:44Z, 15:21Z, 15:22Z y 15:39Z; los hilos ("Gödel segundo teorema: correcto si MGT formalizado coherente con aritmética").
- Para qué en el MGT: ningún sistema se valida a sí mismo (Parte 4 de MGT.md); un MGT formalizado tendría huecos que no se cierran desde dentro; verdadero no es demostrable (Q13, Q17).
- Estado: verificado en fuente secundaria (SEP, 17 dic).

#### Goodstein (1944) y Kirby y Paris (1982).
- Datos: Goodstein, "On the Restricted Ordinal Theorem", *Journal of Symbolic Logic* 9: 33–41. Kirby y Paris, "Accessible Independence Results for Peano Arithmetic", *Bull. London Math. Soc.* 14: 285–293. Ambos según la SEP.
- Qué dice: el teorema de Goodstein es verdadero y la aritmética de Peano no lo demuestra.
- Dónde surgió: preguntas.md, Q17; conversación, 16 dic 05:07Z.
- Para qué en el MGT: ejemplo concreto de que ⊨ es más amplio que ⊢.
- Estado: verificado en fuente secundaria (SEP, 17 dic; el archivo cita Wikipedia, "Goodstein's theorem").

#### Presburger (1929). Aritmética con solo suma.
- Datos: "Über die Vollständigkeit eines gewissen Systems der Arithmetik ganzer Zahlen…", actas del I Congreso de Matemáticos de los Países Eslavos, Varsovia, pp. 92–101; trad. inglesa en *History and Philosophy of Logic* 12(2) (1991): 225–232 (SEP).
- Qué dice: con solo suma es decidible.
- Dónde surgió: matematica/sistema.md.
- Para qué en el MGT: suma decidible frente a producto indecidible (como en la entrada de Matemática, Presburger 1929).
- Estado: verificado en fuente secundaria (SEP, 17 dic).

#### Skolem (1933; 1934). Modelos no estándar de la aritmética.
- Datos: 1934: "Über die Nicht-charakterisierbarkeit der Zahlenreihe mittels endlich oder abzählbar unendlich vieler Aussagen mit ausschliesslich Zahlenvariablen", *Fundamenta Mathematicae* 23(1): 150–161, DOI 10.4064/fm-23-1-150-161 (EuDML: https://eudml.org/doc/212717 ). 1933: artículo sin título verificado, reseñado por Gödel en *Zentralblatt für Mathematik* 7: 193–194 (SEP, "Kurt Gödel").
- Qué dice: existen modelos de la aritmética distintos de los naturales; la construcción de 1933 es una ultrapotencia definible y da un modelo no estándar de la aritmética verdadera (SEP, "Kurt Gödel").
- Dónde surgió: matematica/sistema.md.
- Para qué en el MGT: huecos de la aritmética.
- Estado: 1934 verificado (ficha EuDML, 17 dic); 1933 verificado en fuente secundaria (SEP; MacTutor), título no verificado. El original no se leyó.

#### Tarski (1933; 1935/1936). El concepto de verdad.
- Datos: 1933: "The concept of truth in the languages of the deductive sciences" (en polaco), *Prace Towarzystwa Naukowego Warszawskiego, Wydział III* 34; trad. inglesa ampliada en Tarski 1983 [1956], pp. 152–278 (SEP, "Tarski's Truth Definitions"). La versión alemana de 1935/1936 no aparece en esa bibliografía.
- Qué dice: la verdad como correspondencia entre una oración y lo que dice; un lenguaje no puede definir su propia verdad; la verdad de la aritmética no se define en la aritmética.
- Dónde surgió: logica/sistema.md, secciones 1, 6 y 11; preguntas.md, Q17; resumen.md; Wikipedia, "Tarski's undefinability theorem".
- Para qué en el MGT: H12 (qué hace verdadera una forma); ningún sistema se valida a sí mismo.
- Estado: 1933 verificado en fuente secundaria (SEP, 17 dic); la versión alemana, no verificada.

#### Tarski (1936). Consecuencia lógica (⊨).
- Datos: sin título; vía la SEP, "Logical Consequence" (https://plato.stanford.edu/entries/logical-consequence/).
- Qué dice: todo modelo en que valen las premisas hace verdadera la conclusión.
- Dónde surgió: logica/sistema.md, sección 10.
- Para qué en el MGT: ⊨ es isología de un solo sentido, no transformación.
- Estado: verificado en fuente secundaria (SEP).

#### Tarski (1921). Teorema de la deducción.
- Datos: sin obra; Tarski dijo tenerlo desde 1921.
- Qué dice: el archivo no cita su contenido.
- Dónde surgió: operadores/derivabilidad.md.
- Para qué en el MGT: historia de la derivabilidad (operadores/derivabilidad.md).
- Estado: solo mencionado.

#### Herbrand (1930). Tesis, cap. 3.
- Datos: sin título; vía Franks.
- Qué dice: la derivabilidad de P desde H equivale a que H ⊃ P sea demostrable.
- Dónde surgió: operadores/derivabilidad.md.
- Para qué en el MGT: liga → dentro del lenguaje con ⊢ fuera.
- Estado: verificado en fuente secundaria (Franks).

#### Church (1936). Indecidibilidad de la lógica de primer orden.
- Datos: "An Unsolvable Problem of Elementary Number Theory", *American Journal of Mathematics* 58(2) (abril de 1936): 345–363 (portada de JSTOR y páginas impresas del escaneo; reseña en el JSL); "A Note on the Entscheidungsproblem", *Journal of Symbolic Logic* 1: 40–41, corrección en 101–102.
- Qué dice: no hay procedimiento que decida si una fórmula de primer orden es válida.
- Dónde surgió: logica/sistema.md, sección 11; operadores/derivabilidad.md ("no lo verifiqué aquí").
- Para qué en el MGT: validez indecidible; H8.
- Estado: verificado en fuente secundaria (Wadler; SEP, 17 dic); páginas 345–363 verificadas en el escaneo del original (17 dic). Las páginas 354–363 de la SEP eran un error.

#### Turing (1936). "On Computable Numbers, with an Application to the Entscheidungsproblem".
- Datos: *Proceedings of the London Mathematical Society*, serie 2, 42: 230–265; corrección en 43: 544–546 (SEP).
- Qué dice: ningún procedimiento general decide si un programa termina.
- Dónde surgió: logica/sistema.md, secciones 6 y 11; resumen.md.
- Para qué en el MGT: no hay modo general de saber si una cadena llega a su forma final (H8); G2.
- Estado: verificado en fuente secundaria (SEP, 17 dic).

#### Gentzen (1934–1935). "Untersuchungen über das logische Schließen".
- Datos: *Mathematische Zeitschrift* 39: 176–210 y 405–431 (1935), según Wadler.
- Qué dice: el secuente, una lista Γ, una flecha y una conclusión; ∀ es de Gentzen (1935).
- Dónde surgió: operadores/derivabilidad.md; logica/sistema.md, sección 10.
- Para qué en el MGT: ⊢ como relación entre premisas y conclusión.
- Estado: verificado en fuente secundaria (Wadler, 17 dic; la SEP, "The Development of Proof Theory", según el archivo).

---

### 7. Intuicionismo

#### Brouwer (1907–1908).
- Datos: sin obra concreta; vía la SEP, "Intuitionism in the Philosophy of Mathematics".
- Qué dice: algo existe si se puede construir; niega el tercero excluido; ¬A como A → 1 = 2.
- Dónde surgió: logica/sistema.md, secciones 5 y 9; operadores/negacion.md; preguntas.md, Q13; matematica/sistema.md.
- Para qué en el MGT: Q13, existir frente a poder escribirse; la negación que no devuelve la forma.
- Estado: verificado en fuente secundaria (SEP); sin obra concreta.

#### Heyting (1930). "Die formalen Regeln der intuitionistischen Logik".
- Datos: sin revista en los archivos; vía la SEP, "The Development of Intuitionistic Logic".
- Qué dice: ¬ como signo, en axiomas como ¬a → (a → b); "reducir p a una contradicción"; primer uso de ¬ (p. 43) y de ∧. Carta de 1930 y libro de 1934 sobre el condicional (Wadler cita el de 1934: *Mathematische Grundlagenforschung. Intuitionismus. Beweistheorie*, Springer).
- Dónde surgió: operadores/negacion.md, conjuncion.md, condicional.md.
- Para qué en el MGT: la negación intuicionista pierde la construcción; → como transformador hecho forma (Q8).
- Estado: verificado en fuente secundaria (SEP; Miller; Wadler para 1934).

#### Kolmogorov (1932). Interpretación BHK.
- Datos: "Zur Deutung der intuitionistischen Logik", *Mathematische Zeitschrift* 35: 58–65 (según Wadler).
- Qué dice: probar ∃x φ es dar un a y una prueba de φ(a).
- Dónde surgió: logica/sistema.md, sección 10.
- Para qué en el MGT: guardar el testigo como camino de recuperación.
- Estado: verificado en fuente secundaria (Wadler, 17 dic).

#### Glivenko (1929).
- Datos: sin obra.
- Qué dice: si p es demostrable en la clásica, ¬¬p lo es en la intuicionista.
- Dónde surgió: operadores/negacion.md.
- Para qué en el MGT: el archivo no lo dice; aparece en operadores/negacion.md.
- Estado: verificado en fuente secundaria (SEP, "The Development of Intuitionistic Logic", según el archivo).

---

### 8. Lógicas modales, multivalentes y paraconsistentes

#### Lewis (1912, 1918). Lógica modal (□, ◇); implicación estricta.
- Datos: SEP, "Modal Logic: Origins".
- Qué dice: la lógica modal (□, ◇) y la implicación estricta (según la SEP).
- Dónde surgió: logica/sistema.md, sección 10; operadores/condicional.md ("No verifiqué la crítica moderna de Lewis").
- Para qué en el MGT: lo que el lado lógico tiene y el aritmético no.
- Estado: verificado en fuente secundaria (SEP); la contraparte topológica que menciona el archivo, no verificada.

#### Łukasiewicz (1920). Lógica trivalente.
- Datos: sin obra; vía la SEP, "Many-Valued Logic".
- Qué dice: el tercer valor es "posible".
- Dónde surgió: logica/sistema.md, sección 5; hiperesfera-investigacion.md, sección 2.
- Para qué en el MGT: recuperar la magnitud a costa de la bivalencia.
- Estado: verificado en fuente secundaria (SEP).

#### Kleene (sin año). Lógica trivalente fuerte.
- Datos: sin obra; vía la SEP, "Many-Valued Logic".
- Qué dice: el tercer valor como "ni verdadero ni falso".
- Dónde surgió: hiperesfera-investigacion.md, sección 2.
- Para qué en el MGT: el archivo no lo dice; aparece en hiperesfera-investigacion.md, sección 2.
- Estado: verificado en fuente secundaria (SEP).

#### Zadeh (1965). "Fuzzy sets". Lógica difusa.
- Datos: L. A. Zadeh, "Fuzzy sets", *Information and Control* 8(3) (1965): 338–353, DOI 10.1016/S0019-9958(65)90241-X. Precedido por el informe ERL 64-44 (UC Berkeley, 16 nov 1964): https://apps.dtic.mil/sti/pdfs/AD0608981.pdf
- Qué dice: "A fuzzy set is a class of objects with a continuum of grades of membership", grados entre 0 y 1; intersección como Min[fA(x), fB(x)] y unión como Max (informe de 1964). Son grados de pertenencia; la lectura como grados de verdad, con ∧ = mín, vino después ("lógica difusa"). La lógica de infinitos valores ya estaba en Łukasiewicz y Tarski desde la década de 1920 (Wikipedia).
- Dónde surgió: logica/sistema.md, sección 5; operadores/conjuncion.md ("no la verifiqué en la fuente original").
- Para qué en el MGT: "Entre 0 y 1 también está infinito" (Dan).
- Estado: verificado (ficha Crossref y resumen del original; Min y Max leídos en el informe de 1964, no en el artículo de 1965, 17 dic).

#### Belnap (1977). "A Useful Four-valued Logic".
- Datos: en J. M. Dunn y G. Epstein (eds.), *Modern Uses of Multiple-Valued Logic*, Reidel, 1977, pp. 5–37 (SEP, "Paraconsistent Logic", que da el texto de la entrada pero solo lista la reimpresión de 1992).
- Qué dice: verdadero, falso, ninguno y ambos.
- Dónde surgió: hiperesfera-investigacion.md, sección 2; versiones/v0.5.md ("Distinción, frontera, tetralema": precedentes).
- Para qué en el MGT: lo que no es el ámbar de −0 y +0; precedente de las cuatro posiciones.
- Estado: verificado en fuente secundaria (SEP, 17 dic).

#### Dunn (1976). First Degree Entailment (FDE).
- Datos: "Intuitive Semantics for First Degree Entailment and 'Coupled Trees'", *Philosophical Studies* 29(3): 149–168 (SEP).
- Qué dice: no la citan los archivos; FDE aparece en Priest (2010).
- Dónde surgió: consideraciones.md, "El tetralema en lógica formal" (FDE sin autor).
- Para qué en el MGT: la lógica en que las cuatro posiciones del tetralema tienen sentido.
- Estado: verificado en fuente secundaria (SEP, 17 dic); en los archivos, solo FDE como nombre.

#### Jaśkowski (1948). Lógica discusiva.
- Datos: "Rachunek zdań dla systemów dedukcyjnych sprzecznych", *Studia Societatis Scientiarum Torunensis*, sección A, 1(5): 55–77; trad. inglesa en *Studia Logica* 24 (1969): 143–157 (SEP).
- Qué dice: se puede razonar mientras dos formas chocan, sin explosión.
- Dónde surgió: logica/sistema.md, sección 5; preguntas.md, Q16.
- Para qué en el MGT: H11 y Q16, qué vale mientras dos formas chocan; la explosión como el multiplicar por cero de la lógica.
- Estado: verificado en fuente secundaria (SEP, 17 dic).

#### da Costa (1963). Sistemas formales inconsistentes.
- Datos: la tesis de 1963 no aparece en la bibliografía de la SEP; sí "On the Theory of Inconsistent Formal Systems", *Notre Dame Journal of Formal Logic* 15(4) (1974): 497–510.
- Qué dice: el archivo no cita su contenido.
- Dónde surgió: logica/sistema.md, sección 5; preguntas.md, Q16.
- Para qué en el MGT: como Jaśkowski.
- Estado: verificado en fuente secundaria (SEP, 17 dic): la SEP menciona la tesis de 1963 en el texto, sin entrada bibliográfica; el artículo de 1974 sí está en su bibliografía.

#### Priest (1989). "Dialectic and Dialetheic".
- Datos: *Science & Society* 53(4) (invierno 1989/1990): 388–415 (PhilArchive, 17 dic).
- Qué dice: una lógica dialeteica (paraconsistente) para la dialéctica de Hegel y Marx; el ejemplo es el ser, que se contradice y da el devenir.
- Dónde surgió: consideraciones.md, "Qué pasó con estas teorías al formalizarse" (16 dic).
- Para qué en el MGT: las formalizaciones de la unidad de opuestos son estructuras quietas: falta el devenir.
- Estado: verificado (ficha y texto en PhilArchive, 17 dic; ficha también en la SEP). Matiz: la nada aparece solo de paso, no hay una lógica propia del ser y la nada.

#### Priest (2010). "The Logic of the Catuskoti".
- Datos: *Comparative Philosophy* 1(2), art. 6 (2010); DOI 10.31979/2151-6014(2010).010206; https://scholarworks.sjsu.edu/comparativephilosophy/vol1/iss2/6
- Qué dice: las cuatro posibilidades tienen semántica coherente en lógicas paraconsistentes como First Degree Entailment; en Nāgārjuna "none of these options, or more than one, may hold".
- Dónde surgió: consideraciones.md, "El tetralema en lógica formal" y "Precedentes del fondo sin forma"; versiones/v0.5.md; conversación, 16 dic 16:43Z ("Graham Priest acepta enunciados verdaderos y falsos a la vez, y lo liga a las cuatro opciones de Nāgārjuna. Pero eso ya es una lógica, o sea, una forma"); los hilos ("Priest 2010 resumen, FDE").
- Para qué en el MGT: formalizar el tetralema; el principio de Dan de no definir el fondo (negación *prasajya*); H11.
- Estado: verificado (página del artículo en SJSU, 17 dic; el archivo leyó el resumen).

#### Priest (2018). *The Fifth Corner of Four: An Essay on Buddhist Metaphysics and the Catuṣkoṭi*.
- Datos: Oxford University Press, 2018, 172 pp., ISBN 9780198758716; reseña de Mark Siderits en NDPR (18 may 2019): https://ndpr.nd.edu/reviews/the-fifth-corner-of-four-an-essay-on-buddhist-metaphysics-and-the-catuskoti/
- Qué dice: aparece solo como fuente.
- Dónde surgió: consideraciones.md, Fuentes ("Precedentes del fondo sin forma").
- Para qué en el MGT: el tetralema y una quinta posición.
- Estado: verificado en fuente secundaria (NDPR, 17 dic). En el MGT solo figura en la lista de fuentes.

#### Graham Priest (sin obra) como precedente.
- Datos: sin obra; las obras de Priest están en las entradas anteriores.
- Qué dice: el archivo no cita su contenido.
- Dónde surgió: versiones/v0.5.md, "Qué es nuevo y qué no" ("Distinción, frontera, tetralema: Spencer-Brown; Varela; Lawvere; Belnap; Priest").
- Para qué en el MGT: precedente de "Distinción, frontera, tetralema" en v0.5.
- Estado: solo mencionado (en v0.5); las obras están arriba.

---

### 9. El catuṣkoṭi como lógica

#### Nāgārjuna (c. s. II). *Mūlamadhyamakakārikā* 22.11; el tetralema.
- Datos: sánscrito en lotus-underground; traducción de Garfield, *The Fundamental Wisdom of the Middle Way* (1995), en archive.org (enlaces en nagarjuna/sistema.md).
- Qué dice: "śūnyam iti na vaktavyam aśūnyam iti vā bhavet / ubhayaṃ nobhayaṃ ceti…": es, no es, ambas, ninguna, y se niegan las cuatro.
- Dónde surgió: logica/sistema.md, sección 5; nagarjuna/sistema.md; consideraciones.md; preguntas.md, Q7; versiones/v0.5.md y archivo/contexto.md ("el Foco puede tomar los cuatro valores"); historial.md, C10 y V5.
- Para qué en el MGT: la forma más cercana al fondo (inferido); el procedimiento para reconciliar ("que no haya forma común también es una respuesta posible"); la negación *prasajya*.
- Estado: verificado (sánscrito y traducción de Garfield, según nagarjuna/sistema.md). Lo filosófico de Nāgārjuna queda fuera de este campo.

#### Mīmāṃsā: negaciones *prasajya* y *paryudāsa*.
- Datos: artículo de la Universidad de Bengala del Norte, "Nagarjuna's Reasoning With Non-Implicative Negations" (https://ir.nbu.ac.in/bitstream/123456789/4091/1/Nagarjuna’s%20Reasoning%20With%20Non-Implicative%20Negations.pdf); Tsadra, "Prasajyapratiṣedha".
- Qué dice: *paryudāsa* excluye y afirma otra cosa; *prasajya* solo niega.
- Dónde surgió: consideraciones.md, "Principio propuesto por Dan: no definir el fondo".
- Para qué en el MGT: la negación que niega el fondo sin dejar otra forma; ¬¬A clásica no sirve.
- Estado: verificado en fuente secundaria (artículo de la NBU; Tsadra). Que Bhāviveka la usara explícitamente: verificado en fuente secundaria (Vose 2026; la *Tarkajvālā* citada por Yotsuya 1998; ver Filosofía, Bhāviveka).

---

### 10. *Laws of Form* y sus lectores

#### Spencer-Brown (1969). *Laws of Form*.
- Datos: George Allen and Unwin, Londres, 1969; ediciones: Julian Press/Crown, Nueva York, 1972; Bantam, 1973; E. P. Dutton, 1979 (texto de 1969 con los prefacios de 1972 y 1979); Cognizer, 1994; trad. alemana *Gesetze der Form*, Bohmeier, 1997; 5ª ed. internacional, Bohmeier, 2008 (Wikipedia, "Laws of Form", 17 dic). El MGT la leyó en la edición Dutton de 1979, en un escaneo en línea de autorización desconocida cuyo OCR pierde los símbolos.
- Qué dice: "We take as given the idea of distinction and the idea of indication…"; "Distinction is perfect continence"; axiomas: "The law of calling…", "The law of crossing…"; estados marcado y no marcado; la reentrada da un valor imaginario, "not in space but in time"; el observador y la marca "in the form, identical"; "it is a text book of mathematics, not of logic or philosophy" (prefacio de 1979); "Boole designed his algebra to fit logic, which is a possible interpretation of it"; ± i en el prefacio de 1972.
- Dónde surgió: leyes-de-la-forma/sistema.md (16 dic, a pedido de Dan: "Dale para aterrizar spencer-brown y corresponderlo"); preguntas.md, Q1 (línea 118) y la distinción (línea 260, Dan, 15 dic: "esa distinción es justo lo que hacemos con el foco en el MGT"); consideraciones.md ("Cómo escribir el fondo", "Precedentes del fondo sin forma"); dependencias.md (primer peldaño propuesto); hiperesfera-investigacion.md, secciones 5 y 7; versiones/v0.5.md y archivo/contexto.md (el fondo como espacio en blanco); inventario.md, H39; conversación, 16 dic 00:19Z (primera mención), 05:07Z, 15:38Z, 15:55Z, 17:31Z, 18:07Z, 18:37Z y 17 dic 04:11Z; los hilos.
- Para qué en el MGT: la distinción como operación más primitiva; el estado no marcado como lo más cerca de escribir el fondo sin signo; la hipótesis 11 de Dan (negar la negación conforma, disolverla desenfoca); dibujar ≠ como frontera; reentrada e i.
- Estado: verificado (texto de la edición de 1979 leído en escaneo, según leyes-de-la-forma/sistema.md; datos editoriales en Wikipedia, 17 dic). Sin verificar, según el propio archivo: los dibujos de las iniciales, el apéndice 2 y la ecuación del prefacio de 1972. Hay que cotejar las citas con el libro impreso antes de publicar. Corregido el 16 dic: una cita del observador que no está en el libro.

#### Spencer-Brown (1999). Prólogo a la segunda edición alemana.
- Datos: vía Tydecks (https://www.tydecks.info/online/themen_e_spencer_brown_logik.html).
- Qué dice: llamó *ock* al espacio vacío y lo quería sin nombre y vacío, "nothing at all, not even empty"; "nameless and empty" (hiperesfera-investigacion.md).
- Dónde surgió: leyes-de-la-forma/sistema.md, sección 1; hiperesfera-investigacion.md, sección 5.
- Para qué en el MGT: cómo escribir el fondo sin que el símbolo caiga en el vicio (decisión de Dan del 15 dic).
- Estado: verificado en fuente secundaria (Tydecks, retraducido del alemán; el archivo dice que no son sus palabras originales en inglés).

#### Banaschewski (1977). "On G. Spencer Brown's Laws of Form".
- Datos: *Notre Dame Journal of Formal Logic* 18(3) (julio 1977): 507–509; DOI 10.1305/ndjfl/1093888028; https://projecteuclid.org/download/pdf_1/euclid.ndjfl/1093888028 (autor: B. Banaschewski, McMaster University).
- Qué dice: en el original, "we show that primary algebra is exactly the theory of join and addition (= symmetric difference) of Boolean algebras". Lo que el MGT le atribuía, "nothing but new notation for Boolean algebra", es paráfrasis de Wikipedia y no está en el texto (leyes-de-la-forma/sistema.md, sección 1).
- Dónde surgió: leyes-de-la-forma/sistema.md, secciones 1 y 5; preguntas.md, línea 118 ("el libro original no lo pude leer"); los hilos ("Banaschewski 'new notation for Boolean algebra'"); conversación, 16 dic 15:55Z ("se ha mostrado que su cálculo corresponde al álgebra booleana. Esto viene de quienes lo citan").
- Para qué en el MGT: el hueco "nada nuevo frente a Boole": el sistema no agrega teoremas, agrega una lectura de su origen; la marca y la negación conforman el mismo foco (H39).
- Estado: verificado (copia escaneada del original, *NDJFL* 18(3), p. 507, en https://scispace.com/pdf/on-g-spencer-brown-s-laws-of-form-24o1du2suz.pdf, porque Project Euclid no abrió; ficha en Crossref, 17 dic). Corregido el 17 dic en leyes-de-la-forma/sistema.md (sección 6): la frase de Wikipedia ya no se le atribuye, ni "isomorfa salvo por un detalle, el complemento sin argumentos".

#### Schwartz (1981). "Isomorphisms of G. Spencer-Brown's Laws of Form and F. Varela's Calculus for Self-Reference".
- Datos: Daniel G. Schwartz, *International Journal of General Systems* 6(4) (marzo de 1981): 239–255; DOI 10.1080/03081078108934802 (Crossref; lista de publicaciones del autor en https://www.cs.fsu.edu/~schwartz/research.html ). Crossref registra el título sin las iniciales "G." y "F."; el autor y Wikipedia las ponen. La página de Taylor & Francis no abrió.
- Qué dice: según Wikipedia, probó que el álgebra primaria es equivalente "syntactically, semantically, and proof theoretically" al cálculo proposicional clásico. La bibliografía de Enolagaia la describe como un análisis que "purports to equate Varela's calculus with Kleene's 'total recursive undecidability'". Zwick (2002) remite a Schwartz (1981, tesis doctoral) para axiomatizar con el cálculo de Varela la lógica trivalente de Kleene.
- Dónde surgió: leyes-de-la-forma/sistema.md, sección 1; dependencias.md, "Las otras bases"; preguntas.md, línea 118; los hilos.
- Para qué en el MGT: *Laws of Form* como base: equivale a la lógica proposicional, y por eso puede ir antes de ella en la cadena.
- Estado: ficha verificada (Crossref; autor, 17 dic). La equivalencia, solo en fuente secundaria (Wikipedia); el original no se leyó.

#### Varela (1975). "A Calculus for Self-Reference".
- Datos: *International Journal of General Systems* 2: 5–24 (bibliografía de Enolagaia, 17 dic). Otra fuente lo fecha en 1974, vol. 2, n.º 1.
- Qué dice: los archivos no lo citan; extiende *Laws of Form* con un tercer valor para la autorreferencia.
- Dónde surgió: versiones/v0.5.md (precedente de "Distinción, frontera, tetralema"); título de Schwartz (1981).
- Para qué en el MGT: precedente de la reentrada y de la autorreferencia.
- Estado: verificado en fuente secundaria (Enolagaia); en el MGT, solo mencionado.

#### Kauffman (sin año [2006]). *Laws of Form: An Exploration in Mathematics and Foundations*.
- Datos: https://homepages.math.uic.edu/~kauffman/Laws.pdf (Wikipedia lo fecha en 2006, sin editorial).
- Qué dice: "We take as given the idea of a distinction…" (citado); el estado no marcado como "the absence of a Cross"; la marca que se reingresa oscila y se parece a i, porque i = −1/i; escribir "no marcado" dentro de la marca vacía ya la llena.
- Dónde surgió: consideraciones.md ("Precedentes del fondo sin forma", "Cómo escribir el fondo", 16 dic); leyes-de-la-forma/sistema.md, Fuentes.
- Para qué en el MGT: la dualidad de i como autorreferencia (analogía, no igualdad); nombrar el fondo ya lo conforma.
- Estado: verificado (PDF del autor, según los archivos; "verificado en citas de Kauffman").

#### Kauffman (sin año). "Eigenform".
- Datos: https://homepages.math.uic.edu/~kauffman/Eigenform.pdf
- Qué dice: la reentrada da valores imaginarios, i = −1/i.
- Dónde surgió: hiperesfera-investigacion.md, sección 5.
- Para qué en el MGT: el archivo no lo dice; aparece en hiperesfera-investigacion.md, sección 5.
- Estado: verificado (PDF del autor, según el archivo).

#### Tydecks (sin año). Sobre la lógica de Spencer-Brown.
- Datos: https://www.tydecks.info/online/themen_e_spencer_brown_logik.html
- Qué dice: el archivo no cita su contenido (la cita de Spencer-Brown de 1999 va en su propia entrada).
- Dónde surgió: leyes-de-la-forma/sistema.md.
- Para qué en el MGT: fuente secundaria de leyes-de-la-forma/sistema.md.
- Estado: verificado (página leída, según el archivo).

---

### 11. Teoría de categorías y de tipos como fundamento

#### Lawvere (1964). "An Elementary Theory of the Category of Sets" (ETCS).
- Datos: *Proceedings of the National Academy of Sciences* 52 (1964): 1506–1511 (ficha de la reseña en el *Journal of Symbolic Logic*; PMC300477); versión larga con comentario en *TAC Reprints* 11.
- Qué dice: conjuntos como estructura; "The resulting theory is weaker than ZFC"; con reemplazo es equivalente (Wikipedia, ETCS).
- Dónde surgió: dependencias.md, "Las otras bases"; preguntas.md; conversación, 16 dic 17:31Z ("la teoría de categorías es otra base posible").
- Para qué en el MGT: otra base posible, que también usa lógica.
- Estado: verificado en fuente secundaria (ficha JSL y PMC, 17 dic; Wikipedia, según el archivo).

#### Lawvere, F. William (1973; reimpr. 2002). "Metric spaces, generalized logic, and closed categories".
- Datos: *Rendiconti del Seminario Matematico e Fisico di Milano* XLIII (1973): 135–166. Reimpreso en *Reprints in Theory and Applications of Categories*, n.º 1 (2002): 1–37, con un comentario nuevo del autor, "Author Commentary: Enriched Categories in the Logic of Geometry and Analysis". Recibido el 1 abr 2002, revisado el 24 jun 2002, publicado el 1 sep 2002. MSC 18D20. Ficha: https://emis.muni.cz/journals/TAC/reprints/articles/1/tr1abs.html ; PDF: https://emis.univie.ac.at/journals/TAC/reprints/articles/1/tr1.pdf
- Qué dice (citas del comentario de 2002, pp. 1–3 de la reimpresión):
  - "The closed interval [0,∞] of real numbers as objects, ≥ as maps, + as 'tensor' and truncated subtraction as adjoint 'hom', … constitute a bona fide example of a complete, symmetric, monoidal closed category V."
  - "The inclusion of V0 into V interprets 'true' as zero distance or 'already achieved', but interprets 'false' as infinite distance or 'unattainably expensive'." Aquí V0 es "the cartesian-closed poset V0 of truth-values".
  - "The relation between truth-values V0 and distances V may be understood, informally, in terms of the cost or work required to transform or move one point to another".
  - El orden se invierte, porque las flechas son ≥. Lo explica T. Avery en el n-Category Café (21 feb 2014): hay una flecha x → y si y solo si x ≥ y; el funtor 𝟚 → [0,∞] lleva "false ↦ ∞ and true ↦ 0"; + hace de "y" lógico, con 0 como unidad: https://golem.ph.utexas.edu/category/2014/02/metric_spaces_generalized_logi.html
- Dónde surgió: conversación del canal, 17 dic, 05:28 (respuesta del agente, punto 15); Dan pidió guardarla, 17 dic, 06:22.
- Para qué en el MGT:
  - Tercera manera de representar una magnitud: binario (Boole), entre 0 y 1 (Łukasiewicz, Zadeh), entre 0 e ∞ (Lawvere).
  - En Lawvere, 0 es "verdadero" y ∞ es "falso": las dos formas primarias del modelo como los extremos de la verdad.
  - La distancia como "costo de transformar un punto en otro" se parece a la transformación del MGT.
- Estado: verificado (comentario del autor en la reimpresión de TAC; datos de la ficha de TAC). El cuerpo del artículo de 1973 no lo pude leer: la copia solo daba el comentario y la portada, y el otro espejo no respondió. Las citas son de 2002, no de 1973. Lo del orden invertido viene de Avery (fuente secundaria), no de una frase de Lawvere.

#### Lawvere (1991). "Some Thoughts on the Future of Category Theory".
- Datos: en A. Carboni, M. C. Pedicchio y G. Rosolini (eds.), *Category Theory* (Como, 1990), Lecture Notes in Mathematics 1488, Springer, 1991 (nLab, "unity of opposites").
- Qué dice: en el caso mínimo de un nivel, Lawvere llama al objeto terminal "pure Being" y al inicial "non Being" (en conjuntos, el punto y ∅): "the unique sheaf being the terminal object ("pure Being") and its negative being the initial object ("non Being")". Leerlos como el ser y la nada de Hegel, con el devenir entre ellos (∅ → X → *), es del nLab ("becoming", "category of being"), no de Lawvere.
- Dónde surgió: consideraciones.md, "Precedentes del fondo sin forma" y "Qué pasó con estas teorías al formalizarse"; preguntas.md, línea 56.
- Para qué en el MGT: una dualidad formal entre la que cabe todo objeto; sus polos son ∅ y el punto, no 0 e ∞.
- Estado: verificado en el original (texto en lawverearchives.com, 17 dic) para "pure Being" y "non Being"; la lectura como la nada y el ser de Hegel, en fuente secundaria (nLab, "becoming" y "category of being"), que la presenta como propia. La frase "one might call ∅ 'nothing', call * 'being'" está en la página "unity of opposites" del nLab (comprobado hoy), no en la de Lawvere 1991.

#### Lawvere (1996). "Unity and Identity of Opposites in Calculus and Physics".
- Datos: *Applied Categorical Structures* 4: 167–174, Kluwer, 1996 (nLab).
- Qué dice: la unidad de opuestos como funtores adjuntos.
- Dónde surgió: consideraciones.md, "Qué pasó con estas teorías al formalizarse".
- Para qué en el MGT: el archivo no lo dice; aparece en consideraciones.md, "Qué pasó con estas teorías al formalizarse".
- Estado: verificado en fuente secundaria (nLab, 17 dic).

#### Lawvere (sin obra). Teorema de punto fijo; autorreferencia.
- Datos: sin obra.
- Qué dice: "El MGT puede describirse a sí mismo, pero no decidirlo todo sobre sí mismo".
- Dónde surgió: versiones/v0.5.md, "Posiciones filosóficas: Lawvere y Gödel"; "Qué es nuevo y qué no".
- Para qué en el MGT: el archivo no lo dice; aparece en versiones/v0.5.md, "Posiciones filosóficas: Lawvere y Gödel".
- Estado: solo mencionado.

#### Topos (sin autor).
- Datos: Wikipedia, "Foundations of mathematics".
- Qué dice: el archivo no cita su contenido.
- Dónde surgió: dependencias.md, "Las otras bases".
- Para qué en el MGT: otra base posible (dependencias.md, "Las otras bases").
- Estado: solo mencionado.

#### Curry (1934) y Howard (1969, publicado en 1980). Correspondencia de Curry–Howard.
- Datos: Curry, "Functionality in combinatory logic", *Proceedings of the National Academy of Sciences* 20: 584–590 (1934). Howard, "The formulae-as-types notion of construction", en *To H. B. Curry: Essays on Combinatory Logic, Lambda Calculus, and Formalism*, Academic Press, 1980, pp. 479–491; circuló en privado en 1969. Ambos según Wadler, "Propositions as Types" (*Communications of the ACM*, diciembre 2015; preprint: https://homepage.cs.uiowa.edu/~jgmorrs/eecs762f19/papers/wadler-ch.pdf).
- Qué dice: una demostración es un programa y una proposición es un tipo.
- Dónde surgió: logica/sistema.md, secciones 1 y 10; matematica/sistema.md; dependencias.md.
- Para qué en el MGT: demostrar es transformar; guardar la prueba como objeto para recuperar la derivación.
- Estado: verificado en fuente secundaria (Wadler, 17 dic).

#### Teoría de tipos y fundamentos univalentes (HoTT).
- Datos: nLab, "identity type" (https://ncatlab.org/nlab/show/identity+type), citando el libro de HoTT; Wikipedia, "Foundations of mathematics".
- Qué dice: = como camino entre dos puntos; ≠, que ese camino no puede existir; "Type theoretic foundations have become more common than set-theoretic ones for use in proof assistants".
- Dónde surgió: dependencias.md; hiperesfera-investigacion.md, sección 7.
- Para qué en el MGT: otra base posible; cómo dibujar = y ≠.
- Estado: verificado en fuente secundaria (nLab; Wikipedia).

#### Altenkirch y otros (sin año). Igualdad observacional.
- Datos: https://people.cs.nott.ac.uk/psztxa/publ/obseqnow.pdf (el archivo no nombra autores).
- Qué dice: igualdad por definición (a ≡ b) e igualdad por demostración (a = b); la observacional "reflects the observable behaviour of values rather than their construction".
- Dónde surgió: hiperesfera-investigacion.md, sección 2.
- Para qué en el MGT: la igualdad en dos niveles.
- Estado: verificado (PDF leído, según el archivo).

#### Setoides y el principio de equivalencia (nLab).
- Datos: nLab, sin URL concreta en el archivo.
- Qué dice: cada conjunto trae su igualdad; una definición que no respeta la equivalencia es "evil".
- Dónde surgió: hiperesfera-investigacion.md, sección 2.
- Para qué en el MGT: la igualdad en dos niveles (hiperesfera-investigacion.md, sección 2).
- Estado: verificado en fuente secundaria (nLab, según el archivo).

#### Bradley, Tai-Danae; Terilla, John; Vlassopoulos, Yiannis (2021). "An enriched category theory of language: from syntax to semantics".
- Datos:
  - arXiv 2106.07890 (v1, 15 jun 2021; v2, 18 nov 2021), math.CT y cs.CL: https://arxiv.org/abs/2106.07890
  - Publicado en *La Matematica* 1(2) (2022): 551–580, DOI 10.1007/s44007-022-00021-2 (según Crossref; la página de arXiv no da revista ni DOI).
  - La §5 se titula "A metric space interpretation" y cita a Lawvere como [Law73, Law86]: "Metric spaces, generalized logic and closed categories", *Rend. Sem. Mat. Fis. Milano* 43 (1973): 135–166, DOI 10.1007/BF02924844; "Taking categories seriously", *Revista Colombiana de Matemáticas* 20(3-4) (1986): 147–178. A Lawvere 1969 ("Adjointness in foundations", *Dialectica*) lo citan en la §1.1, no en la §5.
- Qué dice:
  - §5: "One can get from L to M by applying the negative logarithm to each hom object". Es decir, la categoría de probabilidades (valores en [0, 1]) se vuelve una de distancias (valores en [0, ∞]) aplicando −log a cada valor.
  - §5: "The function − ln: [0, 1] → [0,∞] defines an isomorphism of commutative monoidal preorders". La frase sigue: la inversa es a ↦ e^(−a). O sea, −ln no pierde nada: multiplicar probabilidades se vuelve sumar distancias, y se puede regresar.
  - Resumen: "This category is syntactical -- it describes what goes with what."
- Dónde surgió: hiperesfera-investigacion.md, §27 ("Maneras de representar magnitudes y cómo pasar de una a otra", Dan, punto 15), bajo "Sí está publicado"; Dan pidió guardarlas, 17 dic, 07:07 ("Guarda y estudia esas referencias").
- Para qué en el MGT: muestra que el puente entre [0, 1] (Łukasiewicz, probabilidad) y [0, ∞] (Lawvere) ya está publicado; en la tabla de familias de la §27 es el puente −log, que no pierde.
- Estado: verificado (fuente leída: página de arXiv y PDF, §5 y bibliografía; datos de revista solo en Crossref, no abrí la página de Springer).

#### Leinster, Tom (2010; publ. 2013). "The magnitude of metric spaces".
- Datos:
  - arXiv 1012.5857 (v1, 29 dic 2010; v3, 22 ene 2011), math.MG, math.CT, math.GN, math.GT: https://arxiv.org/abs/1012.5857
  - *Documenta Mathematica* 18 (2013): 857–905, DOI 10.4171/dm/415 (según Crossref; ni la página de arXiv ni el PDF leído dan revista).
  - Autor único: Tom Leinster. Título comprobado: "The magnitude of metric spaces".
- Qué dice:
  - Resumen: "Magnitude is a real-valued invariant of metric spaces, analogous to the Euler characteristic of topological spaces and the cardinality of sets." La magnitud es un número real que se le asigna a un espacio con distancias, parecido a contar elementos.
  - Introducción: "The magnitude of a finite metric space can be thought of as the 'effective number of points'." Es decir, cuántos puntos "cuenta" el espacio según qué tan separados estén. La frase es para espacios finitos.
  - Teorema 3.2.2: "The magnitude of a closed interval [0,t] is 1+t/2." En la introducción: "a line segment of length t has magnitude 1+t/2."
- Dónde surgió: hiperesfera-investigacion.md, §27 (Dan, punto 15), bajo "Sí está publicado"; Dan pidió guardarlas, 17 dic, 07:07 ("Guarda y estudia esas referencias").
- Para qué en el MGT: la §27 lo lee como la palabra "magnitude" usada literalmente para un número real que mide cuántos puntos cuenta un espacio, en el marco [0, ∞] de Lawvere; un caso publicado de pasar de contar (discreto) a magnitud (continua).
- Estado: verificado (fuente leída: página de arXiv y PDF, primeros 100 000 caracteres de 114 611; revista solo en Crossref). El ejemplo de la §27 "dos puntos casi pegados cuentan como 1; muy lejos, como 2" no lo cotejé con el texto.

#### Baez, John C.; Fritz, Tobias; Leinster, Tom (2011). "A Characterization of Entropy in Terms of Information Loss".
- Datos:
  - arXiv 1106.1791 (enviado 9 jun 2011; v3, 18 nov 2011): https://arxiv.org/abs/1106.1791
  - *Entropy* 13(11) (2011): 1945–1957, publicado el 24 nov 2011, DOI 10.3390/e13111945 (DOI en la página de arXiv; revista, volumen y páginas en Crossref).
- Qué dice:
  - Resumen: el enfoque "focuses on the `information loss', or change in entropy, associated with a measure-preserving function". No mide la entropía de una distribución, sino cuánto se pierde al pasar por una función.
  - Resumen: "We show that Shannon entropy gives the only concept of information loss that is functorial, convex-linear and continuous."
  - Teorema 2 (§2): con (i) "F(f ◦ g) = F(f) + F(g)", (ii) convexo-linealidad y (iii) "F is continuous", existe "a constant c ≥ 0" con "F(f) = c(H(p) − H(q))". La pérdida es la entropía de antes menos la de después, salvo una constante.
  - §1: "the amount of information lost in the whole process is the sum of the amounts lost at each stage." Las pérdidas de dos pasos seguidos se suman.
  - Único ejemplo del artículo: {a, b} → {c} con medida uniforme, pérdida "ln 2" ("one bit of information").
- Dónde surgió: hiperesfera-investigacion.md, §25 ("Qué persiste y qué se pierde al cambiar de dimensión, a fondo", Dan, punto 8.2), bajo "¿Alguien lo unificó?"; Dan pidió guardarlas, 17 dic, 07:07 ("Guarda y estudia esas referencias").
- Para qué en el MGT: la §25 lo lee como la pieza que pone número a la pérdida de una transformación (punto 4 de su registro de cinco cosas: "Cuánto se pierde"), junto a la adjunción como lo más cercano a una teoría general.
- Estado: verificado (fuente leída: página de arXiv y PDF; datos de revista en Crossref). El ejemplo del dado de la §25 no está en el artículo: es del archivo.

#### nLab. *stuff, structure, property*.
- Datos: https://ncatlab.org/nlab/show/stuff%2C+structure%2C+property (última revisión: 1 feb 2024).
- Qué dice:
  - "F forgets only properties if F is fully faithful"; "F forgets at most structure if F is faithful"; "F forgets at most stuff regardless." Un funtor que olvida solo propiedades es pleno y fiel; uno que olvida a lo más estructura es fiel; cualquiera olvida a lo más "materia".
  - La página atribuye la formalización a Baez, Bartels y Dolan (1998), con exposición posterior de Baez y Shulman (2006), y la idea original a Charles Ehresmann (1958, 1964).
- Dónde surgió: hiperesfera-investigacion.md, §25a (Dan, punto 8.2).
- Para qué en el MGT: primera de las cinco anotaciones por transformación, "qué se olvida: materia, estructura o propiedad"; la hiperesfera → rotaciones 3D se lee como olvido de estructura (un signo).
- Estado: verificado (página leída).

#### Wikipedia. *Adjoint functors*.
- Datos: https://en.wikipedia.org/wiki/Adjoint_functors
- Qué dice: "In a sense, an adjoint functor is a way of giving the most efficient solution to some problem via a method that is formulaic." En el ejemplo del grupo libre, la flecha de la unidad es la "inclusion of generators": meter cada generador como elemento del grupo libre.
- Dónde surgió: hiperesfera-investigacion.md, §25a (Dan, punto 8.2).
- Para qué en el MGT: el adjunto "no devuelve lo perdido, pero mide qué se perdió" (lectura del archivo); base de "elegir la recuperación sin inventar parches" (§26).
- Estado: verificado en fuente secundaria (Wikipedia). La frase sobre la unidad, tal como la devolvió la lectura, habla de un mapa "from the set GX to the set GFGX"; no comprobé de qué parte del artículo sale.

#### nLab. *free functor*.
- Datos: https://ncatlab.org/nlab/show/free+functor (última revisión: 12 oct 2021).
- Qué dice: "Informally, a free functor is a left adjoint to a forgetful functor – part of a free-forgetful adjunction." Lo libre es la vuelta "más barata" de un olvido.
- Dónde surgió: hiperesfera-investigacion.md, §25a (Dan, punto 8.2).
- Para qué en el MGT: el ejemplo del juego (fichas sin reglas): lo libre rearma con las fichas y la diferencia con el original son las reglas olvidadas.
- Estado: verificado (página leída).

#### nLab. *reflective subcategory*.
- Datos: https://ncatlab.org/nlab/show/reflective+subcategory (última revisión: 21 jun 2026).
- Qué dice: "A full subcategory i : C ↪ D is reflective if the inclusion functor i has a left adjoint T"; entre sus caracterizaciones: "The counit ... of the adjunction is a natural isomorphism of functors." Ir y volver no pierde nada exactamente cuando la counidad es isomorfismo.
- Dónde surgió: hiperesfera-investigacion.md, §25a (Dan, punto 8.2).
- Para qué en el MGT: criterio de "la vuelta no pierde nada": recuperación exacta frente a "solo la mejor posible" (punto 2 de las cinco anotaciones).
- Estado: verificado (página leída).

#### nLab. *Galois connection*.
- Datos: https://ncatlab.org/nlab/show/Galois+connection (última revisión: 2 ago 2025).
- Qué dice: "Given posets (A,≤) and (B,≤), a Galois connection between A and B is a pair of order-reversing functions", con a ≤ g(f(a)) y b ≤ f(g(b)). La página abre con la versión que invierte el orden; la forma "α(x) ≤ y ⇔ x ≤ γ(y)" no está en ese arranque.
- Dónde surgió: hiperesfera-investigacion.md, §25, "¿Alguien lo unificó?" (Dan, punto 8.2).
- Para qué en el MGT: la conexión de Galois como uno de los casos de adjunción, "lo más cercano a una teoría general" de la pérdida (lectura del archivo).
- Estado: verificado (página leída). La fórmula citada en el archivo viene de Blanchet 2002 (ver abajo), no de esta página.

#### Willerton, Simon (2014). "Fuzzy Logic and Enriching Over the Category [0,1]" (n-Category Café, 15 mar 2014).
- Datos: https://golem.ph.utexas.edu/category/2014/03/fuzzy_logic_and_enriching_over.html . Entrada del propio Willerton. No es la de Avery (21 feb 2014) que ya cita la entrada de Lawvere.
- Qué dice: el orden de valores de verdad [0, 1] "is isomorphic to the poset we use for metric spaces" (fragmento; la frase sigue con ([0,∞], ≥)).
- Dónde surgió: hiperesfera-investigacion.md, §27, "Sí está publicado" (Dan, punto 15).
- Para qué en el MGT: la correspondencia entre la magnitud en [0, 1] (Łukasiewicz, probabilidad) y en [0, ∞] (Lawvere) ya está publicada.
- Estado: verificado (entrada leída). El archivo no nombra al autor.

---

### 12. Otros, solo mencionados

#### Barwise y Seligman (sin año). Flujo de información.
- Datos: sin obra.
- Qué dice: el archivo no cita su contenido.
- Dónde surgió: versiones/v0.5.md, "Pendientes" ("Revisar precedentes no verificados").
- Para qué en el MGT: precedente por revisar (v0.5, "Pendientes").
- Estado: solo mencionado (v0.5 lo marca no verificado).

#### Solomon, Robert C. (1983). Que Hegel no se puede formalizar.
- Datos: *In the Spirit of Hegel*, Oxford University Press, p. 230 (vía SEP, "Hegel's Dialectics"); ver Filosofía.
- Qué dice: que una formalización de la lógica de Hegel es imposible (p. 230, según la SEP; ver Filosofía).
- Dónde surgió: consideraciones.md, "Qué pasó con estas teorías al formalizarse".
- Para qué en el MGT: formalizar desvirtúa (consideraciones.md, "Qué pasó con estas teorías al formalizarse").
- Estado: verificado en fuente secundaria (SEP, 17 dic).

#### Gödel, problema S1-32 de las pruebas.
- Datos: sin obra.
- Qué dice: consideraciones.md lo califica de "Débil".
- Dónde surgió: consideraciones.md, línea 200 ("Gödel, S1-32 (lógica). Débil").
- Para qué en el MGT: problema histórico de la Serie 1 que respaldó débilmente una consideración.
- Estado: solo mencionado (es un problema de prueba, no una referencia nueva).

## 5. Filosofía

### 1. Madhyamaka: Nāgārjuna, sus traductores y comentaristas

#### Nāgārjuna (c. 150–250 d. C.). *Mūlamadhyamakakārikā* (MMK).
- Datos: sánscrito de la edición en línea de lotus-underground (https://lotus-underground.super.site/resources/library/commentary/nagarjunas-mulamadhyamakakarika-root-stanzas-on-the-middle-way/mlamadhyamakakrik-sanskrit) y de GRETIL (Vaidya 1960; http://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/3_phil/buddh/bsa027_u.htm); inglés de Garfield (1995), Thurman (Columbia) y Ye (2017).
- Qué dice: estrofas usadas: 1.1 (nada surge de sí, de otro, de ambos ni sin causa); 13.8 ("For whomever emptiness is a view, / That one will accomplish nothing", Garfield; "incurable" es de Thurman); 18.7 ("nivṛttam abhidhātavyaṃ nivṛttaś cittagocaraḥ / anutpannāniruddhā hi nirvāṇam iva dharmatā"); 18.9 (lo real descrito solo con negaciones); 22.11 ("'Empty' should not be asserted… Neither both nor neither"); 24.8–24.10 (dos verdades); 24.18 (la vacuidad es designación dependiente, *prajñaptir upādāya*); 25.19 (no hay diferencia entre samsara y nirvana); 25.24 (pacificar la fabricación, *prapañca*).
- Dónde surgió: pregunta de Dan del 15 dic (gzhi frente a śūnyatā); sistema propio `correspondencias/nagarjuna/sistema.md` (16 dic, "El MGT debe estudiar a Nagarjuna"); tablas de `consideraciones.md`.
- Para qué en el MGT: el único precedente que niega definir el fondo sin poner un fondo detrás; da la negación del tetralema, las dos verdades y la designación dependiente. Dan: "La propuesta de Nagarjuna es la más fiel a la que tengo para el fondo".
- Estado: verificado (sistema.md, 16 dic: citas leídas en lotus-underground, Garfield, Thurman y Ye). El sánscrito de 18.7 lo verifiqué en dos ediciones: lotus-underground lee "nivṛttaś cittagocaraḥ" (nominativo); GRETIL y DSBC (Vaidya 1960) leen "nivṛtte cittagocare" (locativo). 25.19 y 24.8 aparecen en `consideraciones.md` sin fuente propia: no verificados por separado.

#### Nāgārjuna (c. 150–250 d. C.). *Vigrahavyāvartanī*, estrofa 29.
- Datos: traducción de Kania (2024), https://archive.aav.iksio.pan.pl/aav_2024_37_02_Kania.pdf
- Qué dice: "yadi kācana pratijñā syān me tata eṣa me bhaved doṣaḥ / nâsti ca mama pratijñā…": "If I had some thesis, then this fault would be mine. But I do not have a thesis".
- Dónde surgió: sistema.md, 16 dic; tabla de la sección 6 ("Sin tesis").
- Para qué en el MGT: corresponde al principio de Dan de no definir lo que llamamos fondo; responde a la objeción de que el principio se refuta a sí mismo.
- Estado: verificado (Kania 2024, según sistema.md).

#### Garfield, Jay L. (1995). *The Fundamental Wisdom of the Middle Way: Nāgārjuna's Mūlamadhyamakakārikā*.
- Datos: traducción y comentario; PDF en https://ia800600.us.archive.org/27/items/NagarjunaTheFundamentalWisdomOfTheMiddleWay/Nagarjuna%20-%20The%20Fundamental%20Wisdom%20Of%20The%20Middle%20Way_text.pdf (Oxford University Press, Nueva York y Oxford, 1995, según el propio PDF).
- Qué dice: traducción inglesa de MMK 1.1, 13.8, 18.9, 22.11, 24.18, 25.24.
- Dónde surgió: sistema.md, 16 dic; corrección del 16 dic, 04:53 ("incurable" es de Thurman; Garfield traduce "no logró nada").
- Para qué en el MGT: traducción de referencia para las definiciones originales.
- Estado: verificado (sistema.md).

#### Garfield, Jay L. (sin año en las fuentes). "Emptiness and Positionlessness".
- Datos: https://jaygarfield.org/wp-content/uploads/2016/09/emptiness-and-positionlessness.pdf
- Qué dice: "Nagarjuna does sincerely claim to assert no proposition, not merely to assert no inherently existent proposition."
- Dónde surgió: sistema.md y consideraciones.md ("Nombrar el fondo produce una dualidad"), 16 dic.
- Para qué en el MGT: alcance de la falta de tesis: no afirmar ninguna proposición sobre el fondo.
- Estado: verificado (sistema.md).

#### Kania, Stanisław Jan (2024). "Nāgārjuna's No-Thesis Statement (Vigraha-vyāvartanī 29) as an Absurd Consequence Revisited". *Acta Asiatica Varsoviensia* 37: 67–84.
- Datos: https://archive.aav.iksio.pan.pl/aav_2024_37_02_Kania.pdf (autor, título, revista, volumen y páginas en el propio PDF).
- Qué dice: traducción de VV 29 (arriba).
- Dónde surgió: sistema.md, 16 dic.
- Para qué en el MGT: fuente de la traducción de VV 29.
- Estado: verificado (sistema.md).

#### Ye Shaoyong (2017). "To Establish the Middle Position on One Truth or Two Truths? A Survey Based on the Mūlamadhyamakakārikā and Its Commentaries". *International Journal of Buddhist Thought & Culture* 27(2): 149–180.
- Datos: https://fh.pku.edu.cn/docs/2018-11/20181119234424438102.pdf (Universidad de Pekín).
- Qué dice: MMK 24.10: "vyavahāram anāśritya paramārtho na deśyate", sin apoyarse en lo convencional no se enseña lo último.
- Dónde surgió: consideraciones.md, "Principio propuesto por Dan: no definir el fondo", 16 dic; cola del hilo "Ajustar el MGT".
- Para qué en el MGT: cómo se habla sin definir: con formas sabiendo que son formas.
- Estado: verificado (consideraciones.md y los hilos).

#### Thurman, Robert A. F. (1984, según las notas de Columbia, para Nāgārjuna; sin año en las fuentes para el *Vimalakīrti*). Traducciones de Nāgārjuna y del *Vimalakīrti-nirdeśa*.
- Datos: citas de Nāgārjuna en notas de clase de Columbia: https://columbia.edu/itc/religion/nonduality/classnotes/oct08/nagarjuna_quotes.html ; *Vimalakīrti* en https://www.wisdomlib.org/buddhism/book/vimalakirti-nirdesa-sutra/d/doc82459.html
- Qué dice: MMK 13.8 con "incurable"; MMK 24.18: "Whatever is relativity, we proclaim that emptiness. It is dependent designation".
- Dónde surgió: corrección del 16 dic, 04:53; consideraciones.md.
- Para qué en el MGT: segunda traducción; mostró que "incurable" no es de Garfield.
- Estado: verificado en fuente secundaria (notas de Columbia).

#### Candrakīrti (s. VII). *Prasannapadā* (comentario a la MMK).
- Datos: sánscrito citado en Oetke, C. (2003), "Prasannapadā 19,3-7 and Its Context", *WZKS* 47: 111–142: https://www.austriaca.at/0xc1aa5576_0x00040b81.pdf ; SEP, "Madhyamaka", §5.2, https://plato.stanford.edu/entries/madhyamaka/
- Qué dice: en sánscrito, "na ca mādhyamikasya svataḥ svatantram anumānaṃ kartuṃ yuktaṃ pakṣāntarābhyupagamābhāvāt": el madhyamika no hace inferencias autónomas porque no acepta otra tesis (cap. 1; LVP ca. p. 16). La SEP lo resume: el madhyamika "does not put forward counter positions in opposition to the claims of other philosophers". Según la SEP, los filósofos Yogācāra no reconocen "that everything, including consciousness itself, is empty", y cita el *Ratnakūṭa-sūtra* con la palabra "incurable" (MMK 13.8).
- Dónde surgió: sistema.md, sección 4 (quién no pone fondo); mensaje del 16 dic, 18:07.
- Para qué en el MGT: segundo caso de rechazo a definir sin poner fondo.
- Estado: el rechazo de tesis propias, verificado en el sánscrito de la *Prasannapadā* citado por Oetke (2003), 17 dic. Lo de Yogācāra y el *Ratnakūṭa*: solo en fuente secundaria (SEP).

#### *Ratnakūṭa-sūtra*.
- Datos: ninguno.
- Qué dice: fuente de "incurable" en MMK 13.8, según Candrakīrti.
- Dónde surgió: consideraciones.md, "Nombrar el fondo produce una dualidad", 16 dic.
- Para qué en el MGT: aclarar de dónde viene la palabra de la traducción.
- Estado: solo mencionado.

#### Bhāviveka (Bhāvaviveka) (s. VI). Uso de la negación *prasajya*.
- Datos: Vose, K. A. (2026). *Splitting the Middle: A History of Middle Way Reasoning*. Wisdom Publications, cap. 1: https://wisdomexperience.org/ebook/splitting-the-middle/chapter-1-logic-and-its-emptiness-sources-of-the-conflict/ ; Yotsuya, K. (1998). "Tsong kha pa における無自性論証と純粋否定". 『仏教文化研究論集』 2: 58–82: https://www.jstage.jst.go.jp/article/todaibusseironshu/2/0/2_3/_html/-char/ja
- Qué dice: según Vose, Bhāviveka leyó la negación del surgir desde sí (MMK 1.1) como "an absolute negation (prasajyapratiṣedha) rather than an implicative negation (paryudāsapratiṣedha)". La *Tarkajvālā* (atribuida a Bhāviveka; parte quizá de un autor posterior) define la negación no implicativa: "med par dgag pa ni dngos po'i ngo bo nyid tsam zhig 'gog par zad kyi" (D dza 59b5–6, citado por Yotsuya): solo niega, sin afirmar otra cosa.
- Dónde surgió: consideraciones.md, "La negación que encaja", 16 dic ("no lo pude verificar en una fuente accesible").
- Para qué en el MGT: precedente de la negación que no deja otra forma en su lugar.
- Estado: verificado en fuente secundaria (Vose 2026; Yotsuya 1998, que cita la TJ en tibetano), 17 dic. No leído en la *Prajñāpradīpa* ni en la TJ mismas; la autoría de la TJ está en discusión.

#### Mīmāṃsā. Distinción entre *prasajya-pratiṣedha* y *paryudāsa*.
- Datos: artículo de la Universidad de Bengala del Norte, "Nagarjuna's Reasoning With Non-Implicative Negations": https://ir.nbu.ac.in/bitstream/123456789/4091/1/Nagarjuna’s%20Reasoning%20With%20Non-Implicative%20Negations.pdf ; Tsadra: https://commons.tsadra.org/index.php/Prasajyapratiṣedha
- Qué dice: *paryudāsa* excluye y afirma otra cosa ("bebe algo que no es agua"); *prasajya* solo niega ("no hay bebida"). Tsadra: "A negation that merely denies the existence of something without implicitly suggesting an alternative" (y definición de Duckworth, *JAAR* 82(4), 2014, pp. 1075–76).
- Dónde surgió: consideraciones.md, 16 dic; cola del hilo "Ajustar el MGT".
- Para qué en el MGT: la negación que corresponde a "negar o rechazar las dualidades" del fondo; la clásica (¬¬A = A) no sirve porque devuelve una forma.
- Estado: verificado en fuente secundaria (artículo NBU y Tsadra; Tsadra comprobado hoy).

#### Priest, Graham (2010). "The Logic of the Catuskoti". *Comparative Philosophy* 1(2).
- Datos: https://scholarworks.sjsu.edu/comparativephilosophy/vol1/iss2/6
- Qué dice: las cuatro posibilidades tienen sentido en lógicas paraconsistentes como First Degree Entailment, pero en Nāgārjuna "none of these options, or more than one, may hold".
- Dónde surgió: consideraciones.md, 16 dic; ya en v0.5 (lista Spencer-Brown, Varela, Lawvere, Belnap, Priest).
- Para qué en el MGT: lectura formal del tetralema; muestra que el tetralema negado no es una forma lógica más.
- Estado: verificado (página del artículo en SJSU, 17 dic; se leyó el resumen). Igual que la entrada de Lógica.

#### Priest, Graham (2018). *The Fifth Corner of Four: An Essay on Buddhist Metaphysics and the Catuṣkoṭi*.
- Datos: Oxford University Press, 2018, 172 pp.; reseña de Mark Siderits en NDPR (18 may 2019): https://ndpr.nd.edu/reviews/the-fifth-corner-of-four-an-essay-on-buddhist-metaphysics-and-the-catuskoti/
- Qué dice: ensayo sobre metafísica budista y el catuṣkoṭi.
- Dónde surgió: lista de fuentes de consideraciones.md ("Precedentes del fondo sin forma").
- Para qué en el MGT: apoyo de "Priest formaliza el tetralema… sin 0 ni ∞".
- Estado: verificado en fuente secundaria (reseña NDPR, 17 dic).

#### Stanford Encyclopedia of Philosophy (SEP), "Nāgārjuna"; SEP, "Madhyamaka"; IEP, "Madhyamaka".
- Datos: https://plato.stanford.edu/entries/nagarjuna/ · https://plato.stanford.edu/entries/madhyamaka/ · https://iep.utm.edu/madhyamaka/
- Qué dice: la vacuidad es "a corrective to a mistaken view of how the world exists", no una realidad primordial.
- Dónde surgió: consideraciones.md, "Correspondencias a explorar", 16 dic.
- Para qué en el MGT: muestra que śūnyatā no es un fondo ni una nada (relación con "el cero no es vacío").
- Estado: verificado en fuente secundaria (SEP e IEP).

#### *Vimalakīrti-nirdeśa sūtra*, cap. 9.
- Datos: traducción de Thurman, https://www.wisdomlib.org/buddhism/book/vimalakirti-nirdesa-sutra/d/doc82459.html
- Qué dice: Vimalakīrti "kept his silence, saying nothing at all"; Mañjuśrī: "Here there is no use for syllables, sounds, and ideas".
- Dónde surgió: mensaje del 16 dic, 04:44 (de memoria, "lo pido verificar"); verificado en consideraciones.md, "¿Alguien sostuvo el fondo sin nombrarlo?".
- Para qué en el MGT: ejemplo de sostener el fondo callando; callar no deja forma que el MGT pueda usar.
- Estado: verificado (consideraciones.md, "verificado").

### 2. Budismo tardío y Dzogchen

#### *Śrīmālādevī-siṃhanāda sūtra* (Sutra de la reina Śrīmālā).
- Datos: https://www.wisdomlib.org/buddhism/book/the-sutra-of-queen-śrīmālā-of-the-lion-s-roar/d/doc59359.html
- Qué dice: "the tathāgatagarbha is the basis, the support, and the foundation".
- Dónde surgió: sistema.md, sección 3 (quién sí lo convirtió en un fondo), 16 dic.
- Para qué en el MGT: ejemplo de tradición que pone la naturaleza de buda como fondo.
- Estado: verificado (cita leída en wisdomlib, según sistema.md).

#### Yogācāra: *ālayavijñāna* (conciencia almacén).
- Datos: Wikipedia, "Eight Consciousnesses": https://en.wikipedia.org/wiki/Eight_Consciousnesses ; objeción madhyamaka vía SEP "Madhyamaka".
- Qué dice: "The store-house consciousness accumulates all potential energy as seeds".
- Dónde surgió: sistema.md, sección 3.
- Para qué en el MGT: segundo ejemplo de fondo puesto.
- Estado: verificado en fuente secundaria (Wikipedia; SEP).

#### Dolpopa Sherab Gyaltsen (1292–1361) y el *shentong* (escuela jonang).
- Datos: Wikipedia, "Rangtong and shentong": https://en.wikipedia.org/wiki/Rangtong_and_shentong
- Qué dice: "there is something which truly exists in an absolute sense"; lo último "is not empty of its own nature".
- Dónde surgió: sistema.md, sección 3.
- Para qué en el MGT: fondo puesto como existente; se ata con el Dao, la Causa de Dionisio, el gzhi y Śrīharṣa.
- Estado: verificado en fuente secundaria (Wikipedia). No se leyó a Dolpopa.

#### Dzogchen: la base (*gzhi*), con Norbu (2000), Van Schaik (2004), Smith (2016) y Longchenpa.
- Datos: Wikipedia, "Ground (Dzogchen)": https://en.wikipedia.org/wiki/Ground_(Dzogchen)
- Qué dice: "the primordial state of any sentient being", que sostiene "all phenomena of saṃsāra and nirvāṇa"; tres aspectos "interdependent" (Norbu): esencia, pureza primordial (*ka dag*); naturaleza, presencia espontánea (*lhun grub*); energía (*thugs rje*). Longchenpa: "empty of being a ground", "base sin base"; en la base no se hallan existir y no existir.
- Dónde surgió: pregunta de Dan, 16 dic, 00:37 ("lo que se diferenciaba el Ghi del Dzogchen y el Sunyata de Nagarjuna"); consideraciones.md y sistema.md.
- Para qué en el MGT: hipótesis H24 (śūnyatā ~ 0, gzhi ~ ∞), luego en tensión (T5) y retirada en parte por Dan; plantea el tercer aspecto como hueco.
- Estado: verificado en fuente secundaria (Wikipedia). Norbu, Van Schaik, Smith y Longchenpa no se leyeron en sus textos.

#### Longchenpa (1308–1364). Sin obra concreta.
- Datos: solo vía Wikipedia "Ground (Dzogchen)".
- Qué dice: "base sin base"; "empty of being a ground".
- Dónde surgió: consideraciones.md.
- Para qué en el MGT: el gzhi nombra y vacía el nombre.
- Estado: verificado en fuente secundaria (Wikipedia).

#### Norbu, Namkhai (2000). Sin título en las fuentes.
- Datos: citado en Wikipedia "Ground (Dzogchen)".
- Qué dice: los tres aspectos son interdependientes; "beyond words and concepts".
- Dónde surgió: consideraciones.md.
- Para qué en el MGT: describe el gzhi.
- Estado: verificado en fuente secundaria (Wikipedia).

#### Van Schaik, Sam (2004) y Smith, Malcolm (2016). Sin título en las fuentes.
- Datos: citados en Wikipedia "Ground (Dzogchen)".
- Qué dice: no se cita nada propio.
- Dónde surgió: lista de fuentes de consideraciones.md.
- Para qué en el MGT: respaldo del artículo de Wikipedia.
- Estado: solo mencionado.

#### Rigdzin Gödem (revelador). *Oración de Kuntuzangpo*.
- Datos: https://www.lotsawahouse.org/tibetan-masters/rigdzin-godem/prayer-of-kuntuzangpo
- Qué dice: "Una base, dos caminos y dos frutos": conciencia y no conciencia, nirvana y samsara; la base está "más allá de los nombres".
- Dónde surgió: consideraciones.md, "¿Sostuvieron su fondo o produjeron dualidades?", 16 dic.
- Para qué en el MGT: muestra que del fondo sale una dualidad, como el foco del MGT.
- Estado: verificado (texto en Lotsawa House, listado como fuente de verificación del 16 dic).

#### *Sutra del corazón* (*Prajñāpāramitā-hṛdaya*).
- Datos: ninguno.
- Qué dice: "forma es vacuidad, vacuidad es forma".
- Dónde surgió: sistema.md, sección 5, y mensaje del 16 dic, 18:37 (la frase es del Sutra, no de Nāgārjuna).
- Para qué en el MGT: separar la lectura de Dan (interdependencia vacuidad-forma) de lo que dice la MMK.
- Estado: solo mencionado.

#### Escuela Huayan: la red de Indra (con Van Norden).
- Datos: Wikipedia, "Indra's net": https://en.wikipedia.org/wiki/Indra%27s_net
- Qué dice: "each jewel being reflected in all of the other jewels"; "each thing that exists is dependent for both its existence and its identity upon every other thing that exists" (Van Norden, citado en Wikipedia).
- Dónde surgió: Dan, 16 dic, 18:36 (otras estructuras de interdependencia además de la dualidad); preguntas.md.
- Para qué en el MGT: estructura de interdependencia todo con todo, alternativa a la dualidad.
- Estado: verificado en fuente secundaria (Wikipedia).

#### *Rūpa* (budismo), *eidos* (Platón), *morphé* (Aristóteles).
- Datos: ninguno.
- Qué dice: la palabra "forma" es antigua.
- Dónde surgió: Dan, 17 dic, 04:35 ("Desde Nagarjuna ya hablaba de formas… Y Platón del mundo de las formas"); respuesta del agente, 04:36.
- Para qué en el MGT: cómo nombrar "forma" respetando definiciones originales.
- Estado: solo mencionado.

### 3. India no budista

#### *Bṛhadāraṇyaka Upaniṣad* 1.4.7 (época védica; sin fecha precisa en las fuentes leídas). Lo indiferenciado (*avyākṛta*) se diferencia por nombre y forma (*nāmarūpa*).
- Datos:
  - Sánscrito y traducción de Swāmī Mādhavānanda, *The Bṛhadāraṇyaka Upaniṣad (with the Commentary of Śaṅkarācārya)*. Wisdomlib da 1950 e ISBN-10 8175051027, sin editorial; tiene un enlace de compra a Motilal Banarsidass que no confirma la editorial. Leído en https://www.wisdomlib.org/hinduism/book/the-brihadaranyaka-upanishad/d/doc117939.html
  - Traducción de Max Müller, I.4.7, en IntraText: https://www.intratext.com/IXT/ENG0070/_P84.HTM. La página no nombra al traductor ni el volumen de los *Sacred Books of the East*. Lo atribuye a Müller un resultado de búsqueda (hinduwebsite.com) que no abrí.
  - Selección traducida por Swami Nikhilananda, sin numeración de versos ni año: https://columbia.edu/itc/religion/f2001//docs/earlyupanish.pdf
- Qué dice:
  - Sánscrito, transliterado: "taddhedaṃ tarhyavyākṛtamāsīt, tannāmarūpābhyāmeva vyākriyata, asaunāmāyamidaṃrūpa iti". Devanāgarī del comienzo: "तद्धेदं तर्ह्यव्याकृतमासीत्".
  - Mādhavānanda: "This (universe) was then undifferentiated. It differentiated only into name and form—it was called such and such, and was of such and such form."
  - Müller: "Now all this was then undeveloped. It became developed by form and name". Pone la forma antes que el nombre.
  - Nikhilananda: "Now, all this universe was then undifferentiated. It became differentiated by name and form".
  - Lo que se diferencia es "esto" (*idam*), el mismo universo, antes y después. *Avyākṛta* quiere decir "no diferenciado todavía", no algo sin propiedades. En el mismo texto, 1.6.1 dice: "trayaṃ vā idam—nāma rūpaṃ karma" ("This (universe) indeed consists of three things: name, form and action", Mādhavānanda): https://www.wisdomlib.org/hinduism/book/the-brihadaranyaka-upanishad/d/doc117943.html
- Dónde surgió: conversación del canal, 17 dic, 05:28 (respuesta del agente, punto 17); Dan pidió guardarla, 17 dic, 06:22.
- Para qué en el MGT:
  - Es lo más cercano a la tríada: lo indiferenciado se parece al fondo; el nombre, al símbolo; la forma, a la forma.
  - Diferencia que hay que respetar: el texto sí nombra lo indiferenciado ("esto", el universo), y en el MGT el fondo nunca se define.
  - 1.6.1 añade un tercero, la acción (*karma*), que se parece a la transformación.
- Estado: verificado (sánscrito y traducción de Mādhavānanda en wisdomlib; traducción de Müller en IntraText). La edición de Olivelle (1998) y la de Hume no las abrí.

#### Jayarāśi Bhaṭṭa (s. VIII). *Tattvopaplavasiṃha* (obra no nombrada en las fuentes).
- Datos: SEP, "Jayarāśi": https://plato.stanford.edu/archives/sum2019/entries/jayaraasi/
- Qué dice: "Jayarāśi seeks neither ultimate foundations for his system or firm basis for his epistemology, ontology or ethics".
- Dónde surgió: sistema.md, sección 4.
- Para qué en el MGT: otro caso que no pone fondo.
- Estado: verificado en fuente secundaria (SEP). El título de la obra es mío, no de las fuentes.

#### Śrīharṣa (s. XII). Sin obra concreta (*Khaṇḍanakhaṇḍakhādya* no se nombra).
- Datos: SEP, "Śrīharṣa": https://plato.stanford.edu/archives/spr2026/entries/sriharsa/
- Qué dice: refuta sin posición propia, pero "Consciousness, for him, is ultimately real".
- Dónde surgió: sistema.md, sección 4.
- Para qué en el MGT: rechaza definir y aun así pone fondo (probablemente).
- Estado: verificado en fuente secundaria (SEP).

### 4. Grecia

#### Homero. *Odisea* 8.170 y 11.367: μορφή (*morphḗ*), los usos más antiguos de la palabra.
- Datos:
  - LSJ, "μορφή", en Scaife ATLAS (Perseus): https://atlas.perseus.tufts.edu/dictionaries/entry/urn:cite2:scaife-viewer:dictionaries.v1:lsj-n68791/
  - Cunliffe, *Lexicon of the Homeric Dialect*, "μορφή", en Scaife ATLAS: https://atlas.perseus.tufts.edu/dictionaries/entry/urn:cite2:scaife-viewer:dictionaries.v1:cunliffe_lex-n6517/
  - Texto griego de *Od.* 8.169–170 con notas de Rob Hardy, Dickinson College Commentaries: https://dcc.dickinson.edu/homer-odyssey/viii-165-198
  - Traducción de D. Frame, "Odysseus and Kingship: Commentary on Odyssey 8.166–177", *Classical Inquiries* (CHS Harvard), 3 jun 2016: https://classical-inquiries.chs.harvard.edu/odysseus-and-kingship-commentary-on-odyssey-8-166-177/
- Qué dice:
  - LSJ: "form, shape"; "twice in Hom. (not in Hes.)". En *Od.* 11.367, "σοὶ δʼ ἔπι μὲν μορφὴ ἐπέων", traduce *comeliness*, la gracia de las palabras. En *Od.* 8.170, "θεὸς μορφὴν ἔπεσι στέφει", traduce *shapeliness* y lo marca "so prob.".
  - Cunliffe: "Beauty, grace". Lee "μ. ἐπέων" (11.367) como "honied speech" y remite a 8.170.
  - *Od.* 8.169–170: "ἄλλος μὲν γάρ τ᾽ εἶδος ἀκιδνότερος πέλει ἀνήρ, / ἀλλὰ θεὸς μορφὴν ἔπεσι στέφει". Hardy explica στέφει como "puts (acc.) around (dat.)": el dios pone *morphḗ* alrededor de sus palabras y hace de ese hombre un buen orador. Frame traduce: "For one man is insignificant in appearance, / but the god crowns his form with words". Las dos versiones construyen la frase de manera distinta.
  - Significado en Homero: no es "forma" en abstracto, sino la gracia o belleza que un dios pone en las palabras. Se opone a εἶδος (*eîdos*), el aspecto físico, en el verso anterior.
- Dónde surgió: conversación del canal, 17 dic, 05:28 (respuesta del agente, punto 17); Dan pidió guardarla, 17 dic, 06:22.
- Para qué en el MGT:
  - Precisa el origen de "forma". En su primer uso, *morphḗ* se aplica a las palabras, no a los cuerpos.
  - Corrige la idea de "forma de las palabras": los diccionarios leen gracia o belleza, no estructura.
  - El par εἶδος y μορφή, aspecto y gracia, ya está en el mismo pasaje.
- Estado: verificado (LSJ y Cunliffe en Perseus; texto griego en DCC). Que sean los usos más antiguos es mi inferencia: LSJ dice "twice in Hom. (not in Hes.)", y Homero es lo más antiguo de la literatura griega, pero ninguna fuente leída dice "el más antiguo".

#### Anaximandro (s. VI a. C.). Fragmento sobre el *ápeiron*, vía Simplicio, *In Phys.* 24,13 (DK 12 A9; el fragmento es DK 12 B1).
- Datos: traducción de Curd (según los hilos; no la pude confirmar). IEP, "Anaximander" (D. L. Couprie): https://iep.utm.edu/anaximander/ ; Wikipedia, "Apeiron": https://en.wikipedia.org/wiki/Apeiron (Simplicio *in Phys.* 24,13 = DK 12 A9; Hipólito, *Haer.* I 6,1 = DK 12 A11 y B2).
- Qué dice: "Whence things have their origin, / Thence also their destruction happens, / As is the order of things" (IEP, trad. de Couprie): las cosas vuelven a aquello de lo que nacieron, "pagándose justicia" según el orden del tiempo. Atributos: sin origen, "unborn and immortal" (Aristóteles, *Fís.* 203b6-10, DK 12 A15, según IEP); "eternal and ageless" (Hipólito, DK 12 A11 y B2, según Wikipedia). Sin confirmar hoy: que de él se separen caliente y frío, "indestructible" y "contiene y gobierna todo".
- Dónde surgió: Dan, 16 dic, 16:14 y 16:43 ("El Apeiron original… se parece a lo que propuso Nagarjuna?"); corrección del agente (antes atribuyó el ápeiron a Aristóteles); tabla de precedentes. Volvió a salir en la conversación del canal, 17 dic, 05:28 (respuesta del agente, punto 17); Dan pidió guardarla, 17 dic, 06:22.
- Para qué en el MGT: fondo con propiedades; contraste con Nāgārjuna; "ápeiron no tiene propiedades" fue corregido (conjuntos.md).
- Estado: verificado en fuente secundaria (IEP para el fragmento y Aristóteles; Wikipedia para la página de Simplicio, la numeración DK y Hipólito). No abrí Simplicio ni Diels-Kranz. La traducción de Curd no está comprobada. IEP no menciona a Hipólito.

#### Hipólito (s. III). *Refutación de todas las herejías* (no nombrada).
- Datos: *Haer.* I 6,1 = DK 12 A11 y B2, según Wikipedia, "Apeiron": https://en.wikipedia.org/wiki/Apeiron. IEP, que la entrada daba como fuente, no menciona a Hipólito.
- Qué dice: el arjé de Anaximandro es "eternal and ageless" (según Wikipedia).
- Dónde surgió: tabla de precedentes, consideraciones.md.
- Para qué en el MGT: respaldo de que el ápeiron tiene propiedades.
- Estado: solo mencionado.

#### Pitagóricos. Tabla de opuestos.
- Datos: ninguno.
- Qué dice: límite e ilimitado como primera pareja de opuestos.
- Dónde surgió: respuesta del agente, 16 dic, 16:15; Dan, 16:43 ("No a la versión pitagórica dual").
- Para qué en el MGT: nombrar el fondo produce una dualidad.
- Estado: solo mencionado (sin fuente).

#### Platón (s. IV a. C.). Doctrinas no escritas; teoría de las formas.
- Datos: Wikipedia, "Plato's unwritten doctrines": https://en.wikipedia.org/wiki/Plato%27s_unwritten_doctrines ; Aristóteles, *Metafísica* 987b.
- Qué dice: lo Uno y la Díada indefinida (lo grande y lo pequeño); en disputa si la Díada se deriva de lo Uno.
- Dónde surgió: consideraciones.md, "¿Sostuvieron su fondo o produjeron dualidades?", 16 dic; Dan, 17 dic ("Platón del mundo de las formas").
- Para qué en el MGT: otro fondo del que sale una dualidad.
- Estado: verificado en fuente secundaria (Wikipedia). *Met.* 987b no leído; teoría de las formas solo mencionada.

#### Aristóteles (s. IV a. C.). *Categorías*, cap. 10.
- Datos: IntraText: https://www.intratext.com/IXT/ENG2240/_PA.HTM (traductor no consta).
- Qué dice: cuatro oposiciones: correlativos (doble y mitad), contrarios, posesión y privación, afirmación y negación. "There may be a change from possession to privation, but not from privation to possession".
- Dónde surgió: preguntas.md, Q19 (dualidad de forma y de foco), 16 dic.
- Para qué en el MGT: precedente de un opuesto asimétrico, de un solo sentido; los correlativos quedan como posible tercer tipo.
- Estado: verificado (IntraText; los hilos: "Aristóteles Categorías 10").

#### Aristóteles (s. IV a. C.). *Física* III, 4–8 (en especial III.6, 207a21–26).
- Datos: https://classics.mit.edu/Aristotle/physics.3.iii.html ; Kotwick y Pfeiffer, "How to think the Infinite": https://www.utsc.utoronto.ca/people/pfeiffer/wp-content/uploads/sites/38/2020/04/Kotwick-Pfeiffer-How-to-think-the-Infinite.pdf
- Qué dice: "lo infinito es la materia de la completitud de la magnitud, y lo que es un todo en potencia, no en acto"; infinito potencial frente a actual (rechazado); cita el ápeiron de Anaximandro para criticarlo.
- Dónde surgió: tabla de precedentes; pregunta de Dan, 16 dic, 01:39 ("Qué no pudiste verificar de Schelling, Böhme y Aristóteles?").
- Para qué en el MGT: potencial y realización; en Aristóteles el potencial es el ∞ como proceso, en Dan el potencial es el 0.
- Estado: verificado (MIT Classics, 16 dic). Sin verificar la numeración Bekker de otras dos frases.

#### Aristóteles. *Energeia* (sin obra concreta).
- Datos: ninguno.
- Qué dice: *energeia* es lo que está en acto; de ahí "energía".
- Dónde surgió: Dan, 16 dic, 16:14 (cuadro 2 × 2 materia/energía, potencial/realizado); preguntas.md.
- Para qué en el MGT: dato de la palabra, no de la física.
- Estado: solo mencionado.

#### Plotino (s. III). *Enéadas* V.5.6 y VI.9.3.
- Datos: VI.9: https://ccel.org/ccel/plotinus/enneads.vii.ix.html ; V.5.6: https://platonismo.hyperlogos.info/ennead-v-5-6 ; SEP, "Plotinus": https://plato.stanford.edu/entries/plotinus/
- Qué dice: lo Uno "no es ninguna de todas las cosas… sin forma"; "Uno" solo niega la pluralidad; llamarlo causa dice algo de nosotros. De lo Uno sale lo otro que se hace Intelecto.
- Dónde surgió: encargo al hilo, 16 dic, 01:24; tabla "Quién lo deja sin determinar (verificado con los textos)".
- Para qué en el MGT: niega todo y aun lo llama Uno y Bien; del fondo sale una dualidad.
- Estado: verificado (consideraciones.md, "verificado con los textos, 16 dic").

#### Sexto Empírico (s. II–III). *Esbozos pirrónicos* (*Outlines of Pyrrhonism*).
- Datos: traducción de R. G. Bury (1933), versión abreviada: https://sites.wofford.edu/wp-content/uploads/OUTLINES%20OF%20PYRRHONISM%20abridged.pdf ; otra selección de Bury: https://users.manchester.edu/Facstaff/SSNaragon/Online/texts/316/Sextus%20Empiricus,%20Pyrrhonism.pdf ; Wikipedia, "Epoché".
- Qué dice: "'Suspense' is a state of mental rest owing to which we neither deny nor affirm anything" (libro I, cap. 4, "What Scepticism Is"); las frases escépticas se eliminan a sí mismas "just as aperient drugs do not merely eliminate the humours from the body, but also expel themselves along with the humours".
- Dónde surgió: mensaje del 16 dic, 16:43 (Pirrón, de memoria); sistema.md, sección 4; consideraciones.md.
- Para qué en el MGT: el paralelo occidental más cercano a MMK 22.11: no pone fondo, suspende.
- Estado: verificado en fuente secundaria. La definición es PH I 10, en el cap. 4 del libro I: la sección la da impresa Dunphy, *Philosophia* 51 (2023) ("neither reject nor posit", PH I 10), y el capítulo Bury (cap. IV, "What Scepticism Is") y Mates (§4). La analogía de los purgantes está en PH I.206, y también en PH II.188 y *M* 8.480 (artículo "Skepticism and Medicine", https://krieger.jhu.edu/philosophy/wp-content/uploads/sites/7/2013/02/SkepticismMedicine.pdf, que menciona también Diógenes Laercio 9.76). El griego no lo leí.

#### Pirrón de Élide (c. 360–270 a. C.). Sin obra.
- Datos: ninguno.
- Qué dice: suspende el juicio, sin afirmar ni negar.
- Dónde surgió: mensaje del 16 dic, 16:43 ("de memoria, por verificar"); luego sustituido por Sexto.
- Para qué en el MGT: candidato a parecerse a Nāgārjuna.
- Estado: solo mencionado.

### 5. China

#### Laozi (trad.). *Daodejing* 1, 14, 25, 40, 42.
- Datos: Legge: https://www.gutenberg.org/files/216/216.txt , https://sacred-texts.com/tao/sbe39/sbe39049.htm , https://ns1.yellowbridge.com/onlinelit/daodejing25.php ; Lin Yutang y chino: https://pages.ucsd.edu/~dkjordan/chin/Dawderjing.html
- Qué dice: 1: 道可道，非常道 ("The Tao that can be told of / Is not the Absolute Tao", Lin Yutang); 14: "la forma de lo sin forma"; 25: "I do not know its name, and I give it the designation of the Tao" (Legge), "lo llamo Grande", "madre de todo"; 42: "El Dao produjo el uno, el uno el dos…".
- Dónde surgió: encargo al hilo, 16 dic, 01:24; tablas de consideraciones.md y sistema.md.
- Para qué en el MGT: nombra con un nombre que dice provisional; sí pone fondo; del fondo sale la dualidad por pasos.
- Estado: verificado (consideraciones.md, "verificado con los textos").

#### Zhuangzi (s. IV a. C.). *Zhuangzi*, cap. 2, "Qiwulun".
- Datos: IEP, "Zhuangzi": https://iep.utm.edu/zhuangzi
- Qué dice: una regresión que niega un primer comienzo: 有始也者，有未始有始也者，有未始有夫未始有始也者; el sabio se asienta en el eje del Dao: 彼是莫得其偶，謂之道樞.
- Dónde surgió: sistema.md, sección 4 ("No está claro" si pone fondo).
- Para qué en el MGT: caso dudoso; la regresión sin comienzo toca la tensión de la cadena sin forma primera.
- Estado: verificado en fuente secundaria (IEP) y el chino verificado: la frase del eje en un PDF de la Universidad Nacional de Taiwán (https://politics.ntu.edu.tw/wp-content/uploads/2011/03/莊子.pdf) y en extractos de Würzburg; la regresión en Würzburg y en una tesis de la NTU (張堯程, 2017, sobre la edición de 王叔岷), 17 dic.

### 6. Neoplatonismo, mística cristiana y Cábala

#### Pseudo-Dionisio Areopagita (c. 500). *Teología mística*, cap. 5.
- Datos: traducción de Jones (1999), *The Divine Names and the Mystical Theology*, Marquette University Press, según Wikiquote: https://en.wikiquote.org/wiki/Pseudo-Dionysius_the_Areopagite ; otra traducción, en PDF (traductor no consta): https://www.cuke.com/pdf-2013/f/pd-myst-theol.pdf ; SEP: https://plato.stanford.edu/entries/pseudo-dionysius-areopagite/
- Qué dice: "It is beyond assertion and denial… it is also beyond every denial" (PDF, traductor no consta); "we neither position nor deny it" y "the all-complete and single cause of all" (Jones, vía Wikiquote).
- Dónde surgió: mensaje del 16 dic, 16:43 (de memoria); verificado en consideraciones.md.
- Para qué en el MGT: el más cercano a no determinar, pero pone una causa; se ata con el Dao y el gzhi.
- Estado: verificado (consideraciones.md y los hilos).

#### Meister Eckhart (c. 1260–1328). Sermones 2, 48 y LVI.
- Datos: SEP, "Meister Eckhart": https://plato.stanford.edu/entries/meister-eckhart/ ; sermón LVI: https://faculty.umb.edu/gary_zabel/Courses/Spinoza/Texts/EckSermLVI.htm
- Qué dice: la Deidad, "without mode or properties"; el *grunt*, "neither this nor that", "el desierto silencioso"; Dios obra, la Deidad no; el retorno va "al fondo".
- Dónde surgió: encargo al hilo, 16 dic, 01:24 (la Gottheit); tablas de consideraciones.md.
- Para qué en el MGT: nombra con una negación; el fondo da una dualidad (Dios y Deidad).
- Estado: verificado (consideraciones.md; sermones 2 y 48 vía SEP, LVI en texto).

#### Nicolás de Cusa (1440). *De docta ignorantia*.
- Datos: SEP, "Nicolaus Cusanus": https://plato.stanford.edu/entries/cusanus/ ; Gutschmidt y Carl (2024), Cantor y Cusa: https://link.springer.com/article/10.1007/s11153-023-09897-8
- Qué dice: en lo máximo absoluto coinciden máximo y mínimo; el círculo de radio infinito tiene por circunferencia una recta; la esfera infinita "whose center is everywhere and whose circumference is nowhere"; se capta "incomprensiblemente". Cantor llamó a su Absoluto el máximo absoluto de Cusa.
- Dónde surgió: tabla de precedentes, 16 dic; `matematica/direccion.md` (precedente filosófico de la dirección al infinito).
- Para qué en el MGT: los extremos coinciden en un infinito; su fondo es el máximo, no algo que no es ni 0 ni ∞.
- Estado: verificado en fuente secundaria (SEP). No se verificó que Cusa influyera en Kepler o Desargues.

#### Böhme, Jakob (1620). *Seis puntos teosóficos* (*Sex puncta theosophica*).
- Datos: traducción de Earle (1920): https://dn711103.ca.archive.org/0/items/cu31924029351644/cu31924029351644.pdf
- Qué dice: el Ungrund es "una nada eterna", "como un ojo que ve", "una voluntad"; "dos principios, aunque solo hay uno" (I.1, 37).
- Dónde surgió: encargo al hilo, 16 dic, 01:24; Dan, 16:14 ("Bohme y Ungrund no tienen fondo?").
- Para qué en el MGT: fondo nombrado que se manifiesta por contrarios; se parece más a Anaximandro que a Nāgārjuna.
- Estado: verificado (Earle 1920, según consideraciones.md y los hilos). Falta *Von der Gnadenwahl*.

#### Ein Sof (Zohar) e Isaac Luria (tzimtzum).
- Datos: Jewish Encyclopedia, "En Sof": https://www.jewishencyclopedia.com/articles/5746-en-sof ; Jewish Virtual Library, "Ein Sof": https://www.jewishvirtuallibrary.org/ein-sof
- Qué dice: "sin forma y sin semejanza"; prohibido darle forma o nombre; las sefirot emanan; en Luria el tzimtzum deja un espacio vacío.
- Dónde surgió: tablas de consideraciones.md, 16 dic.
- Para qué en el MGT: sin atributos, pero su nombre dice "sin fin".
- Estado: verificado en fuente secundaria (enciclopedias).

### 7. Idealismo alemán

#### Hegel, G. W. F. (1812). *Wissenschaft der Logik*, libro I (Ser).
- Datos: alemán, Projekt Gutenberg: https://projekt-gutenberg.org/authors/georg-wilhelm-friedrich-hegel/books/wissenschaft-der-logik/chapter/5 ; inglés, marxists.org: https://www.marxists.org/reference/archive/hegel/works/hl/hl083.htm y https://www.marxists.org/reference/archive/hegel/works/hl/hlbeing.htm ; SEP, "Hegel's Dialectics".
- Qué dice: „Seyn, reines Seyn, – ohne alle weitere Bestimmung"; „Das reine Seyn und das reine Nichts ist also dasselbe"; su verdad es „das Werden" (§§132–134 en marxists). *Aufheben* tiene „den gedoppelten Sinn": aufbewahren y ein Ende machen; „So ist das Aufgehobene ein zugleich Aufbewahrtes, das nur seine Unmittelbarkeit verloren hat"; *tollere* „geht nur bis zum Emporheben".
- Dónde surgió: Dan, 16 dic (10 mensajes: "Para Hegel el fondo es una determinación?", "Aufhebung es el fondo para Hegel?"); tablas de consideraciones.md; preguntas.md (Aufhebung, Q15; P13 en inventario).
- Para qué en el MGT: sin determinación pero no es fondo; la dualidad como motor; el Aufhebung como camino de recuperación que pierde la inmediatez.
- Estado: verificado (textos en Projekt Gutenberg y marxists.org). Se corrigió el "eleva" que se dijo en el canal.

#### Hegel, G. W. F. (1807). *Fenomenología del espíritu*, Prólogo, §50.
- Datos: https://www.marxists.org/reference/archive/hegel/works/ph/phprefac.htm
- Qué dice: llama "lifeless schema" al esquema triple que atribuye a Kant.
- Dónde surgió: Dan, 16 dic, 15:21 ("Hegel no propuso Tesis, Antítesis y Síntesis?"); consideraciones.md.
- Para qué en el MGT: aclarar que la tríada no es el motor de Hegel.
- Estado: verificado (marxists.org, según consideraciones.md).

#### Hegel, G. W. F. *Enciclopedia de las ciencias filosóficas*, §80.
- Datos: alemán en hegel-system.de: https://hegel-system.de/de/enz79-82-froeb.htm ; inglés en marxists.org: https://www.marxists.org/reference/archive/hegel/works/sl/sl_vi.htm
- Qué dice: „Das Denken als Verstand bleibt bei der festen Bestimmtheit und der Unterschiedenheit derselben gegen andere stehen; ein solches beschränktes Abstraktes gilt ihm als für sich bestehend und seiend." ("Thought, as Understanding, sticks to fixity of characters and their distinctness from one another").
- Dónde surgió: consideraciones.md, "Qué pasó con estas teorías al formalizarse".
- Para qué en el MGT: formalizar fija una forma.
- Estado: verificado (alemán y traducción inglesa, 17 dic). La página alemana no dice la edición de la *Enciclopedia*.

#### Kant, Immanuel. Sin obra.
- Datos: ninguno.
- Qué dice: Hegel le atribuye el esquema triple.
- Dónde surgió: consideraciones.md; mensaje del 16 dic, 05:09.
- Para qué en el MGT: genealogía de la tríada.
- Estado: solo mencionado.

#### Fichte, J. G. (1795). *Grundriss des Eigentümlichen der Wissenschaftslehre, in Rücksicht auf das theoretische Vermögen*.
- Datos: Encyclopedia.pub, "Thesis, antithesis, synthesis": https://encyclopedia.pub/entry/32030
- Qué dice: "Fichte was the first to use the trilogy of words together" en esa obra; "Hegel never used the terms himself".
- Dónde surgió: el agente dijo en el canal que la tríada era de Fichte (16 dic, 15:21); el hilo lo marcó sin verificar.
- Para qué en el MGT: quién formuló tesis, antítesis y síntesis.
- Estado: verificado en fuente secundaria (Encyclopedia.pub; comprobé hoy que dice eso). No verificado en Fichte: la ficha del nLab de la obra y la SEP "Fichte" (2008) no mencionan la tríada.

#### Chalybäus, Heinrich Moritz (1837). Sin obra en las fuentes.
- Datos: Wikipedia, "Heinrich Moritz Chalybäus": https://en.wikipedia.org/wiki/Heinrich_Moritz_Chalyb%C3%A4us
- Qué dice: popularizó tesis, antítesis y síntesis como de Hegel (1837, según el canal).
- Dónde surgió: corrección en el canal, 16 dic, 05:09.
- Para qué en el MGT: aclarar que la tríada no es de Hegel.
- Estado: verificado en fuente secundaria (Wikipedia; los hilos: "Chalybäus verificado").

#### Schelling, F. W. J. (1809). *Philosophische Untersuchungen über das Wesen der menschlichen Freiheit* (SW VII 406–408).
- Datos: Baab, *MThZ* 67 (2016): https://mthz.ub.lmu.de/MThZ/article/download/5134/5397 ; artículo en *Kabiri*: https://journals.library.mun.ca/index.php/kabiri/article/download/3373/2938 ; SEP, "Schelling": https://plato.stanford.edu/entries/schelling/
- Qué dice: „Urgrund oder vielmehr Ungrund"; solo puede designarse como la „absolute Indifferenz" de fondo y existencia (SW VII 406); no tiene "predicate, except as the very lacking of a predicate, without it being on that account a nothingness or non-thing" (trad. Love y Schmidt 2006, p. 69; alemán final: „ein Nichts oder ein Unding wäre"); "the Ungrund divides itself into two exactly equally eternal beginnings" (SW VII 408).
- Dónde surgió: encargo al hilo, 16 dic, 01:24; Dan, 16:43 ("El Ungrund se parece a lo que propuso Nagarjuna?").
- Para qué en el MGT: nombra la falta de predicado como predicado; del fondo sale una dualidad.
- Estado: verificado en fuente secundaria (Baab 2016, *Kabiri*) para "Urgrund oder vielmehr Ungrund", "absolute Indifferenz" y SW VII 408. La frase de que no tiene otro predicado que no tenerlo: verificada en la traducción inglesa de Love y Schmidt (2006, pp. 68–69), citada por Leung (2022, nota 19; https://research-repository.st-andrews.ac.uk/bitstream/handle/10023/25620/Leung_2022_CCP_Nothingness_without_Reserve_CC.pdf) y Moss (*Cogency*), 17 dic. El alemán completo (se espera „Prädicatlosigkeit", que Frisch 2023 trae en su índice) no lo leí; tampoco la página SW exacta de esta frase.

#### Baab, Florian (2016). „Wir haben eine ältere Offenbarung als jede geschriebene, die Natur." Probleme epistemischer Rekonstruktionen des Absoluten am Beispiel von F. W. J. Schelling und Wolfgang Welsch. *Münchener Theologische Zeitschrift* 67: 363–371.
- Datos: https://mthz.ub.lmu.de/MThZ/article/download/5134/5397
- Qué dice: cita textual de Schelling, SW VII 406.
- Dónde surgió: consideraciones.md, "Lo que no se pudo verificar".
- Para qué en el MGT: única fuente del alemán de Schelling.
- Estado: verificado (según consideraciones.md y los hilos).

#### Solomon, Robert C. (1983). *In the Spirit of Hegel: A Study of G.W.F. Hegel's "Phenomenology of Spirit"*.
- Datos: New York: Oxford University Press, 1983; vía SEP, "Hegel's Dialectics" (Maybee): https://plato.stanford.edu/archives/win2025/entries/hegel-dialectics/
- Qué dice: "that a formalization of Hegel's logic, however ingenious, is impossible" (p. 230, en nota según la SEP); las transiciones de Hegel "are anything but entailments" (p. 230).
- Dónde surgió: consideraciones.md, "Qué pasó con estas teorías al formalizarse".
- Para qué en el MGT: formalizar desvirtúa (hipótesis de Dan).
- Estado: verificado en fuente secundaria (SEP, 17 dic). No leí el libro.

#### Priest, Graham (1989). "Dialectic and Dialetheic".
- Datos: *Science & Society* 53(4) (invierno 1989/1990): 388–415. Texto: https://philarchive.org/archive/PRIDAD
- Qué dice: una lógica dialeteica (paraconsistente) para la dialéctica, con valores "non-empty subsets of {T,F}"; de Hegel toma el ejemplo del ser: "The most primitive category, being, produces a contradiction… This is therefore the category of becoming". "formal logic is perfectly valid in its domain, but dialectical (dialetheic) logic is more general" (p. 395).
- Dónde surgió: consideraciones.md, misma tabla.
- Para qué en el MGT: las versiones formales son estructuras quietas, falta el devenir.
- Estado: verificado (PhilArchive y SEP, 17 dic). Matiz: no es una lógica para "el ser y la nada" en particular; la nada solo aparece de paso.

#### Lawvere, F. William (1991, 1996), en contexto hegeliano.
- Datos: nLab, "Aufhebung": https://ncatlab.org/nlab/show/Aufhebung ; nLab, "unity of opposites": https://ncatlab.org/nlab/show/unity+of+opposites
- Qué dice: Lawvere (1991) llama al objeto terminal "pure Being" y al inicial "non Being"; leer ∅ y el punto como la nada y el ser de Hegel, con el devenir entre ellos, es del nLab ("one might call ∅ 'nothing', call ∗ 'being' and then call this unity of opposites 'becoming'"); la unidad de opuestos como funtores adjuntos.
- Dónde surgió: tabla de precedentes, 16 dic; preguntas.md (hueco de Riemann).
- Para qué en el MGT: una dualidad formal que vuelve forma el fondo; sus polos son ∅ y el punto, no 0 e ∞.
- Estado: verificado en fuente secundaria (nLab) para la lectura hegeliana; "pure Being" y "non Being", verificados en Lawvere (1991): https://lawverearchives.com/wp-content/uploads/2024/12/1991-some-thoughts-on-the-future-of-category-theory.pdf

### 8. Siglos XIX–XXI

#### Cantor, Georg (1883, 1899). *Grundlagen einer allgemeinen Mannigfaltigkeitslehre* (1883) y carta a Dedekind (1899), en su faceta filosófica y teológica.
- Datos: Wikipedia, "Absolute infinite": https://en.wikipedia.org/wiki/Absolute_infinite ; Gutschmidt y Carl (2024), *International Journal for Philosophy of Religion* (inferido de la DOI 10.1007/s11153-023-09897-8): https://link.springer.com/article/10.1007/s11153-023-09897-8 ; Welch y Horsten, "Reflecting on Absolute Infinity": https://people.maths.bris.ac.uk/~mapdw/AbsInf-submitted.pdf
- Qué dice: lo Absoluto "no admite ningún tipo de determinación", "solo se reconoce, nunca se conoce"; lo llama absoluto, infinito, "en Dios"; lo identifica con el máximo absoluto de Cusa.
- Dónde surgió: tabla de precedentes y "Quién lo deja sin determinar", 16 dic.
- Para qué en el MGT: niega toda determinación y aun lo nombra; su formalización (clases propias, reflexión) conserva solo que ninguna forma lo alcanza.
- Estado: verificado en fuente secundaria (Wikipedia, Gutschmidt y Carl), marcado "verificado con los textos, 16 dic". Los títulos de 1883 y 1899 son míos, no de las fuentes.

#### Peirce, Charles S. (1898). Conferencias de Cambridge: borrador de "The Logic of Continuity" (CP 6.215–217).
- Datos: CP 6.215–217; pasaje paralelo en *Reasoning and the Logic of Things* (ed. Ketner, Harvard University Press, 1992), pp. 258–260, según Peirce-L: https://www.mail-archive.com/peirce-l@list.iupui.edu/msg00385.html ; también https://mail-archive.com/peirce-l@list.iu.edu/msg00560.html
- Qué dice: "We start, then, with nothing, pure zero"; "this pure zero is the nothing of not having been born. It is the germinal nothing, in which the whole universe is involved or foreshadowed. As such, it is absolutely undefined and unlimited possibility -- boundless possibility."
- Dónde surgió: tabla de precedentes, 16 dic.
- Para qué en el MGT: lo más cercano al 0 potencial de Dan, pero lo hace fondo.
- Estado: verificado en fuente secundaria (Peirce-L, 17 dic). No leído en CP ni en RLT; el título de la conferencia ("Logic of Continuity" o "Logic of Events") varía en la fuente.

#### Wittgenstein, Ludwig (1921). *Tractatus Logico-Philosophicus*, 6.522, 6.54 y 7.
- Datos: alemán, póster de la Ruhr-Universität Bochum (7): https://ruhr-uni-bochum.de/phil-alt/tagungen/wittgenstein/poster/TractatusZitate.pdf ; alemán de 6.522 citado por Munz (2024), *Colloquium: New Philologies* 9(1–2): https://colloquium.aau.at/index.php/Colloquium/article/view/199/167 ; inglés, apunte de Speaks (Notre Dame): https://academicweb.nd.edu/~jspeaks/courses/2007-8/43904/_HANDOUTS/wittgenstein-value-unsayable.pdf
- Qué dice: 7: „Wovon man nicht sprechen kann, darüber muß man schweigen"; 6.54: tirar la escalera; 6.522: "There are, indeed, things that cannot be put into words. They make themselves manifest. They are what is mystical."
- Dónde surgió: mensaje del 16 dic, 04:44 (de memoria); sistema.md y consideraciones.md.
- Para qué en el MGT: callar ante el fondo; no dice si pone fondo.
- Estado: 7 verificado (Bochum; los hilos "TLP 7 verificado"). 6.522 verificado en inglés (Speaks) y en alemán en fuente secundaria (Munz 2024, que cita la Werkausgabe de Suhrkamp, 1989): „Es gibt allerdings Unaussprechliches. Dies zeigt sich, es ist das Mystische".

#### Heidegger, Martin (1929). "Was ist Metaphysik?".
- Datos: alemán en GA 9 (*Wegmarken*), p. 120: https://www.beyng.com/pages/de/GA09/GA09.120.html ; inglés de Groth (https://ia801805.us.archive.org/25/items/ApolloHumanRightsBooks/61346898-Heidegger-What-is-Metaphysics.pdf) y de Sheehan (https://swap.stanford.edu/was/20151211033644mp_/https://religiousstudies.stanford.edu/wp-content/uploads/1929-WHAT-IS-METAPHYSICS-2013-NOV.pdf); PDF de Bard (Klostermann, 5.ª ed.): https://www.bard.edu/library/pdfs/Heidegger-Was_ist_Metaphysik.pdf
- Qué dice: „Der alte Satz ex nihilo nihil fit enthält dann einen anderen, das Seinsproblem selbst treffenden Sinn und lautet: ex nihilo omne ens qua ens fit"; „Sein und Nichts gehören zusammen, aber nicht weil sie beide…" (GA 9: 120). En el epílogo: „Aber dieses Nichts west als das Sein".
- Dónde surgió: consideraciones.md, "Quién lo deja sin determinar".
- Para qué en el MGT: la nada no es ente, pero es origen.
- Estado: verificado (alemán GA 9: 120 y dos traducciones inglesas, 17 dic).

#### Derrida, Jacques (1968). "La différance".
- Datos: traducción inglesa de Alan Bass, en *Margins of Philosophy*, University of Chicago Press, Chicago, 1982, pp. 3–27: https://web.stanford.edu/class/history34q/readings/Derrida/Differance.html
- Qué dice: *différance* "is literally neither a word nor a concept"; "there is no name for it at all, not even the name of essence or of Being, not even that of 'différance'".
- Dónde surgió: sistema.md, sección 4; mensaje del 16 dic, 18:07.
- Para qué en el MGT: otro caso que no pone fondo, tomado como tesis filosófica.
- Estado: verificado (sistema.md; texto en Stanford).

#### Badiou, Alain (1988). *L'être et l'événement*.
- Datos: reseña en NDPR, "Being and Event": https://ndpr.nd.edu/news/being-and-event/
- Qué dice: la matemática es la ontología; el vacío (∅) es lo único que se presupone para construir los números.
- Dónde surgió: tabla de precedentes, 16 dic; preguntas.md.
- Para qué en el MGT: su vacío es una forma; el 0 de Dan no es vacío.
- Estado: verificado en fuente secundaria (reseña NDPR).

#### Rotman, Brian (1987). *Signifying Nothing: The Semiotics of Zero*.
- Datos: lecturas en Stanford: https://web.stanford.edu/class/history34q/readings/Rotman/Rotman_Origins.html y https://web.stanford.edu/class/history34q/readings/Rotman/Rotman_Metasubject.html
- Qué dice: el cero es un metasigno, "meta-sign initiating the activity of the counting subject", signo de la ausencia de otros signos.
- Dónde surgió: tabla de precedentes, 16 dic; hiperesfera-investigacion.md, 17 dic.
- Para qué en el MGT: el cero no es vacío, pero no lo hace potencial de todos los números.
- Estado: verificado (transcripción del cap. 2, "Emergence of a Meta-Subject", pp. 27–56, en Stanford; igual que la entrada de Semiótica).

#### Tewari, Animisha (2023). "Zero, Śūnya and Pūrṇa: A Comparative Analysis". *Comparative Philosophy* 14(1): 156–178.
- Datos: https://scholarworks.sjsu.edu/cgi/viewcontent.cgi?article=1569&context=comparativephilosophy
- Qué dice: el cero como vacío y plenitud a la vez, como no dualidad.
- Dónde surgió: tabla de precedentes, 16 dic.
- Para qué en el MGT: 0 e ∞ como pareja; la influencia de la vacuidad en el cero es especulativa.
- Estado: verificado (la tabla de precedentes dice que su columna "Qué le atribuye" se verificó el 16 dic con los textos; URL del artículo mismo). No lo volví a abrir hoy.

## 6. Correcciones a los archivos del modelo

Cada caso se volvió a verificar en la fuente antes de corregir. El 17 dic se corrigieron en los archivos solo los mal atribuidos (ocho puntos); MGT.md no se tocó.

### Corregidas en los archivos (17 dic)

1. **Banaschewski (1977)**, leyes-de-la-forma/sistema.md: "nothing but new notation for Boolean algebra" es la paráfrasis de Wikipedia, no suya. El original dice "exactly the theory of join and addition (= symmetric difference) of Boolean algebras" (Project Euclid). "Isomorfa salvo por un detalle, el complemento sin argumentos" tampoco es suyo.
2. **Lawvere (1991)**, consideraciones.md: Lawvere llama al terminal "pure Being" y al inicial "non Being"; leerlos como ser y nada de Hegel, con ∅ → X → *, es del nLab. La frase "one might call ∅ 'nothing'" está en el nLab, "unity of opposites", no en "Aufhebung".
3. **Rotman**, hiperesfera-investigacion.md: las tres capas (Person, Subject, Agent) son de quien hace matemáticas, no del signo; están en "Toward a Semiotics of Mathematics" (*Semiotica* 72, 1988) y en "The Technology of Mathematical Persuasion" (1998), no en *Signifying Nothing*.
4. **Hjelmslev**, hiperesfera-investigacion.md: literariness.org trae tres de las cuatro citas (pp. 52, 76, 79); "open net" está en p. 57 según Taverniers (2008) y steinea.ca.
5. **van Emden (2002)**, direccion.md: arXiv cs/0210015 es de M. H. van Emden solo; Hickey, Ju y van Emden es el trabajo de 2001 en que se apoya.
6. **Grabiner**, calculo.md: el título de 1983 es correcto; el enlace de Harvard era otro artículo suyo (*Historia Mathematica* 5, 1978: 379–409). Se citan los dos.
7. **Grabiner, "ε en 1821"**, calculo.md: no está en su artículo. Lo dice Freudenthal (*DSB*, 1981, p. 137), según Katz (2021); la tabla y la fuente ya lo atribuyen así.
8. **hiperesfera-investigacion.md, §25 y §28** (17 dic, al guardar sus fuentes):
   - Takens: "almost always a diffeomorphism" es de la tesis de Garland (2018); Takens dice "generic property" y "embedding", con 2m + 1 valores.
   - Whitney da 2n y Takens 2n + 1: "casi la misma regla", no la misma.
   - El ejemplo del dado no es de Baez, Fritz y Leinster.
   - La fórmula α(x) ≤ y ⇔ x ≤ γ(y) es de las notas de Blanchet (2002), no de la ficha de Cousot.
   - Mandelbrot (1980) trata z → λz(1 − z); el PDF "mconn" es la prueba de Kahn (2001), no Douady y Hubbard (1982); Norton (1982) se titula "Generation and display…", según Crossref.
   - "No aporta nada nuevo" (Mandelbrot de cuaterniones) es lectura del archivo, no de Knill.

### Verificadas sin corregir (no estaban mal atribuidas)

- **Church (1936a):** páginas 345–363.
- **Mac Lane (1963):** el texto está abierto en INSPIRE (CERN); Rice (hdl 1911/62865) es solo la ficha. hiperesfera-investigacion.md §8 dice "no encontrado".
- **Brahmagupta:** la frase de preguntas.md Q7 es la traducción de Plofker del verso 18.33 (en Katz, ed., 2007); falta nombrarla.
- **Peirce:** "All necessary reasoning is diagrammatic" es de "PAP" (1906, NEM 4: 314), según Stjernfelt; forma casi igual en EP 2:212. hiperesfera-investigacion.md no da la fuente.
- **Schwartz (1981):** ficha verificada (DOI 10.1080/03081078108934802); la equivalencia con el cálculo proposicional sigue solo en Wikipedia.
- **Rotman, enlace:** en consideraciones.md el enlace rotulado *Signifying Nothing* lleva a "Absence of an Origin", que no trae "number among numbers".
- **Hopf (1935) y la identidad de Euler:** solo aparecen en la conversación, no en los archivos.

### Segunda revisión del archivo (17 dic)

Se releyó entero, por campos. Del modelo solo se tocaron calculo.md e hiperesfera-investigacion.md (puntos 7 y 8). Lo que cambió aquí:
- Citas y datos corregidos contra la fuente (por ejemplo, Mathews: el 2 a 1 es de Φ₁; von Neumann 1923, pp. 199–208; Garfield, MMK 13.8).
- Estados ajustados a lo que de verdad se leyó (por ejemplo, Kuratowski y Aczel pasan a *solo mencionado*).
- Campos que faltaban en algunas entradas, y campos en otro orden.
- Fuentes de hiperesfera-investigacion.md §25–§28 que faltaban (53, incluidas las siete del punto 15 de Dan, 17 dic, 07:07): cinco subsecciones nuevas en Matemática (18 a 22).
- Lawvere (1991): esta sección y la entrada decían que "one might call ∅ 'nothing'" no estaba en el nLab. Sí está, en "unity of opposites" (comprobado hoy).
- Entradas nuevas, por pedido de Dan (17 dic, 06:22): *Bṛhadāraṇyaka Upaniṣad* 1.4.7, Homero (μορφή), Lawvere (1973), Arnold (1974), Moffatt (1969), Clifford (1876), Misner y Wheeler (1957), Wheeler (1962 y 1962 [1960]). Anaximandro, Hipólito y Hjelmslev (*Prolegomena*) se completaron.

## 7. Pendientes de verificar

Las 16 que no estaban verificadas se verificaron el 17 dic (algunas solo en fuente secundaria). Quedan partes sin comprobar. Las fuentes que Dan puede conseguir están en fuentes-pendientes.md.

- **Matemática:** el ∘ de composición de Bourbaki; el título del artículo de Skolem de 1933; el texto de Freudenthal en el *DSB*; los originales de Borsuk (1933), Radon (1917), Sierpiński (1915), Douady y Hubbard (1982), Feigenbaum (1978), Julia y Fatou (solo en fuentes secundarias); la revista y el DOI de Knill (2023); la frase de Smith, Solmon y Wagner (1977) sobre proyecciones finitas.
- **Física:** el valor −0,51(1)·Ω de la fase de Berry medida con neutrones y la frase del dipolo en Li y Wang (2026); el cuerpo de Arnold (1974), su idioma original y su traductor; el artículo de Moffatt (1969); la fecha de lectura de Clifford (21 feb 1870, solo en Wikipedia); el texto de Misner y Wheeler (1957) y si dice "mass without mass"; el contenido de *Geometrodynamics* y su año (1962 o 1963).
- **Lógica:** el original de Schwartz (1981); el apéndice 2 de *Laws of Form* y la ecuación de su prefacio de 1972; el cuerpo de Lawvere (1973): las frases sobre "true" y "false" son del comentario de 2002.
- **Semiótica:**
  - Hjelmslev, *Prolegomena*: leer el libro (préstamo con inicio de sesión en archive.org, o un ejemplar físico) para fijar las páginas de la ed. de 1961 y el capítulo de cada cita; "open net" da p. 57 (Taverniers) o pp. 35–36 (blog de Turku).
  - Saussure: identificar la traducción del extracto de umsl.edu y dar las páginas, o citar el *Cours* en francés.
  - Goguen 1999: leer la Definición 2 del capítulo de LNCS 1562.
  - Peirce: confirmar en los *Collected Papers* el término "representamen", y leer NEM 4: 314.
- **Filosofía:** las ediciones de Olivelle y Hume de la *Bṛhadāraṇyaka* y la editorial de la de Mādhavānanda; que *Odisea* 8.170 y 11.367 sean el uso más antiguo de μορφή (inferido de LSJ); de Anaximandro, la traducción de Curd, la separación de caliente y frío, "indestructible" y "contiene y gobierna todo", y Simplicio y Diels-Kranz en el original; el alemán de Schelling ("Prädicatlosigkeit") y su página SW; lo de Yogācāra y el *Ratnakūṭa* en la *Prasannapadā* de Candrakīrti; el griego de Sexto (PH I 10); Peirce (1898) en CP o RLT; MMK 24.8 y 25.19 por separado; la tríada de Fichte en el *Grundriss* mismo; *Metafísica* 987b (Platón) y la numeración Bekker de dos frases de *Física* III; que Cusa influyera en Kepler o Desargues; *Von der Gnadenwahl* de Böhme; la edición de la *Enciclopedia* de Hegel.
- **Lectura pendiente:** "Schelling and Nagarjuna: the 'Night Absolute', Openness, and Ungrund", Marquette University e-Publications (philosophy faculty 586). No se abrió; no cuenta en los totales.

## 8. Cómo mantener este archivo

- Cada referencia nueva que salga en la conversación, en un hilo o en un archivo se agrega aquí, en su campo, con el mismo formato y su estado.
- Nada se borra: si una cita resulta mal atribuida, se corrige la entrada y se anota la corrección en la sección 6.
- Un estado solo sube a *verificado* cuando alguien lee la fuente, y la entrada dice cuál.
- Al citar en el MGT o en una correspondencia, se toma la cita de aquí y se usan las definiciones originales del autor, sin agregarles propiedades.
- Al cambiar una entrada, se actualiza la tabla del resumen.
