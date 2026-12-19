# MGT: correspondencias con los ceros e infinitos con dirección

2026-12-16 · Dan · MGT v0.10

Revisión de literatura: qué de lo hablado sobre ceros e infinitos con signo, dirección y tamaño ya existe, dónde, y qué no encontré. Marcas: **existe**, **existe en parte**, **no lo encontré**. "No lo encontré" dice dónde busqué; no afirma novedad.

## 1. Ceros e infinitos con signo o dirección

**Existe.**

| Pieza | Dónde | Qué tan igual |
| --- | --- | --- |
| +0 y −0 | IEEE 754; Kahan, "Branch Cuts for Complex Elementary Functions, or Much Ado About Nothing's Sign Bit" (1987) | Igual. Kahan: con cero con signo las funciones "can all be continuous up to and onto their boundary slits"; sin él, "must be discontinuous on one side of each slit". El signo del cero dice de qué lado se llegó. |
| ∞ con dirección | Mismo Kahan: "different representations of infinity are customarily associated with different paths that tend to infinity" | Igual en intención: la dirección registra el camino. |
| Cuatro ceros complejos | Kahan: "All four zeros ±0 ± i0 are arithmetically equal", pero el signo de la parte imaginaria elige el lado del corte: √(−1 − i0) = +0 − i. Lista diez valores de arg para resultados cero o infinitos, y cómo redondean productos y cocientes hacia ellos | Un 0 exacto con dirección discreta, dentro de una aritmética de punto flotante |
| ∞ con ángulo complejo | Mathematica, `DirectedInfinity[z]`: "a positive real multiple of the complex number z"; `ComplexInfinity` = dirección desconocida | Igual para ∞. Multiplicar por un número cambia la dirección. No hay cero dirigido. |
| Recta real extendida (dos ∞) y proyectiva (un ∞) | Estándar; el artículo de cero con signo dice que IEEE modela "a variant of the extended real number line" | Igual. |
| SymPy | oo, −oo y zoo (∞ complejo, sin ángulo); sin cero con signo (wiki "Infinities and Singularities") | Solo signo para ∞ |
| Ruedas (Carlström) | Añaden ⊥ a la recta proyectiva para que dividir entre cero tenga sentido; sin signo ni dirección | No |
| Recta proyectiva orientada | Stolfi, geometría proyectiva orientada: la recta tiene "two additional points at infinity, (1,0) and (-1,0)", y se ve como círculo | Igual para ±∞ distintos sobre un círculo. |

Fuentes: [SymPy](https://www.github.com/sympy/sympy/wiki/Infinities-and-Singularities) · [Ruedas](https://en.wikipedia.org/wiki/Wheel_theory) · [Kahan 1987](https://people.freebsd.org/~das/kahan86branch.pdf) · [DirectedInfinity](https://reference.wolfram.com/language/ref/DirectedInfinity.html) · [Cero con signo](https://en.wikipedia.org/wiki/Signed_zero) · [Geometría proyectiva orientada](https://en.wikipedia.org/wiki/Oriented_projective_geometry)

## 2. Cada número de la esfera de Riemann con su círculo de direcciones

**Existe** como piezas sueltas.

- **Blow-up real orientado.** Reemplaza el origen de ℂ por "a circle whose points represent the oriented real lines"; es pasar a coordenadas polares, ℝ≥0 × S¹ → ℂ. Popescu-Pampu, "An introduction to real oriented blowups…" (2025). Igual a poner un círculo de direcciones en 0; en ∞ es lo mismo por z ↦ 1/z.
- **0 exacto con ángulo que se multiplica.** El mismo artículo trata (ℝ≥0 × S¹, ·) como monoide multiplicativo y dice que la proyección a ℂ "is a morphism of multiplicative monoids"; el blow-up se define como morfismos de monoides. Los puntos (0, u) son ceros exactos con ángulo u, y (0, u)·(s, v) = (0, uv): el producto suma los ángulos. Solo multiplica; sumar dos de esos ceros no está definido.
- **Esfera + dirección en cada punto = fibrado tangente unitario T¹S² ≅ RP³ ≅ SO(3), con S³ como cubierta doble.** Notas "Bundle Examples" (Stony Brook): el fibrado de esferas de S² "is diffeomorphic to RP³ which is of course, diffeomorphic to SO(3)", y la fibración de Hopf S¹ → S³ → S² da RP³ como fibrado sobre S² al cociente por la antípoda.
- **Por qué no quedan en el 12 y el 6:** en el círculo de direcciones (T¹S²) sí quedan opuestos, en el 12 y el 6. El cuarto de vuelta es solo en la cubierta doble S³, donde cada dirección aparece dos veces: +0 en el 12 y el 6, −0 en el 3 y el 9.
- **Que +0 y −0 queden a un cuarto de vuelta por la cubierta doble:** sale del ángulo medio de los cuaterniones, que es estándar. Un giro de ángulo θ es el cuaternión cos θ/2 + sen θ/2 · eje, y q y −q dan el mismo giro (Reed, "Why quaternions double-cover"). +0 y −0 son direcciones opuestas en el mismo punto: difieren en un giro de π, que en S³ es π/2, un cuarto de la vuelta completa. No es un hallazgo nuestro; es una consecuencia directa.

Fuentes: [Popescu-Pampu](https://arxiv.org/pdf/2507.11982) · [Bundle Examples](https://www.math.stonybrook.edu/~sunscorch/examples/Bundle_Examples.pdf) · [Reed](https://reedbeta.com/blog/why-quaternions-double-cover)

## 3. Opuestos como polos, foco al centro, tamaño como radio

**Existe.** Segunda pasada (16 dic): lo que en la primera marqué como no encontrado está en los complejos no estándar y en las escalas en el infinito.

- **Línea entre −∞ y +∞ con los opuestos en los extremos:** es la compactificación radial de ℝ¹. La compactificación radial añade "a sphere of dimension dim(X)−1 at infinity" (Kottke, "Functorial compactification of linear spaces", con 1/r como función de borde, siguiendo a Melrose). Para ℝ¹ esa esfera es S⁰ = {−∞, +∞}: la recta extendida. Para ℝ³ es una bola cerrada cuyo borde es la esfera de direcciones. El centro es el origen.
- **Signo en el polo y tamaño en el radio:** son las coordenadas polares, ℝ∖{0} = S⁰ × ℝ>0 (signo por magnitud). Estándar.
- **Juntar +∞ y −∞ en un solo ∞:** es pasar de la recta extendida a la proyectiva. Estándar.
- **Infinitos de distintos tamaños:** existen en los hiperreales (Robinson; Keisler, *Elementary Calculus*, 1.5, compara H con H²), los surreales (Conway: ω, ω+1, ω/2, √ω, ω², SEP "Infinity", suplemento) y el campo de Levi-Civita (d infinitesimal fijo, d⁻¹ infinito).
- **Tamaño y ángulo a la vez, alrededor del mismo centro: complejos no estándar (*ℂ).** Isabelle/HOL formaliza *ℂ ("hcomplex = complex star") con módulo `hcmod`, argumento `harg` y forma polar `hrcis r a` = r(cos a + i sen a), con De Moivre (`NSDeMoivre`). Un número es r·e^{ia} con r hiperreal: si r es infinitesimal, es un cero con tamaño y ángulo; si r es infinito, un infinito con tamaño y ángulo. Cada tamaño r es un círculo |z| = r alrededor del 0; en *ℝ³, una esfera. Es un campo (por transferencia desde ℂ), así que se suma, multiplica y divide igual que en ℂ.
- **El 0 exacto sigue sin ángulo.** El ángulo vive en los infinitesimales, no en el 0. La parte estándar de ε·e^{ia} es 0, y se pierden el tamaño y el ángulo. El halo (mónada) del 0, el conjunto de lo infinitamente cercano a 0, es la nube con tamaño y dirección.
- **Esfera de Riemann no estándar.** Strobel, "First Steps in Non-Standard Projective Geometry" (2018), define el espacio proyectivo sobre hiperreales e hipercomplejos, *ℂℙ^d, que con d = 1 es la esfera de Riemann no estándar. Los puntos con coordenadas infinitas son puntos ordinarios; su sombra estándar los manda al ∞ de siempre. Ese colapso al tomar la sombra es el que propuso Dan al reducir la línea a un solo ∞.
- **Tamaños de infinito con borde (lo que llamé choque):** también existe. En el cálculo de scattering de Melrose, la compactificación radial tiene la esfera al infinito como borde y los órdenes se miden con potencias de la función de borde ρ: un símbolo de orden m es ρ^m por algo suave (Hassell, Melrose y Vasy, "Spectral and scattering theory for symbolic potentials of order zero"). El tamaño del infinito queda como exponente en el borde, no como radio. Hardy, *Orders of Infinity* (1910), ordena los ritmos de crecimiento: f crece más que φ cuando f/φ → ∞, sobre la escala logarítmico-exponencial de du Bois-Reymond.
- **Campo de Levi-Civita complejo y series de Hahn:** no los leí a fondo. El artículo de Shamseddine y Berz (2005) sobre series de potencias en campos de Levi-Civita no dice en su resumen si trata el caso complejo.
- **Blow-up con pesos:** existe en geometría algebraica (Andreatta, "Lifting weighted blow-ups"): pesos distintos por coordenada. Da escalas a las direcciones, no tamaños al infinito; no es lo mismo que lo nuestro.
- **Precedente filosófico:** Nicolás de Cusa, *De docta ignorantia*: la esfera infinita "whose center is everywhere and whose circumference is nowhere", y la coincidencia de opuestos, donde máximo y mínimo coinciden; el círculo que crece se vuelve recta al infinito (SEP "Cusanus").

Busqué en: compactificación radial (Kottke, Melrose; Hassell, Melrose y Vasy), hiperreales (Keisler), complejos no estándar (Isabelle/HOL), geometría proyectiva no estándar (Strobel), surreales (SEP), Levi-Civita, Hardy, blow-ups con pesos, geometría proyectiva orientada, álgebra geométrica conforme y Cusa.

Fuentes: [Kottke](https://arxiv.org/pdf/1712.03902) · [Keisler 1.5](https://math.libretexts.org/Workbench/Elementary_Calculus:_An_Infinitesimal_Approach_(Keisler)/01:_Real_and_Hyperreal_Numbers/1.5:_Infinitesimal,_Finite,_and_Infinite_Numbers) · [Surreales, SEP](https://plato.stanford.edu/entries/infinity/surreal-numbers.html) · [Levi-Civita](https://en.wikipedia.org/wiki/Levi-Civita_field) · [Cusanus, SEP](https://plato.stanford.edu/entries/cusanus/) · [Isabelle NSComplex](https://isabelle.in.tum.de/website-Isabelle2013-1/dist/library/HOL/HOL-NSA/NSComplex.html) · [Strobel](https://arxiv.org/pdf/1804.01850) · [Hassell, Melrose y Vasy](https://math.mit.edu/~rbm/papers/HMV1proc.pdf) · [Hardy](https://archive.org/details/ordersofinfinity00harduoft) · [Andreatta](https://arxiv.org/pdf/1609.00156)

## 4. Sumar opuestos

**Existe.** Cada sistema responde distinto:

| Sistema | ∞ + (−∞) | (+0) + (−0) |
| --- | --- | --- |
| Límites | Indeterminado | — |
| IEEE 754 (redondeo al más cercano) | NaN | +0 (tabla de casos especiales de Intel, Nios II) |
| Mathematica | Depende de las direcciones; si no es único, `Indeterminate` | — |
| Transreales (Anderson, 1997) | Nulidad Φ = 0/0, fuera de la recta | 0 sin signo |
| Hiperreales | Depende de los tamaños: H + (−H) = 0, (H + 1) + (−H) = 1, H + H infinito (Keisler, tabla 1.5.1) | 0 |
| Surreales | ω + (−ω) = 0 | 0 |

La regla de las flechas (gana el polo de la flecha más larga, queda la diferencia, iguales regresan al centro) es la suma de un campo ordenado: lo que hacen los hiperreales y los surreales. No es nueva.

Los transreales no fueron aceptados por la comunidad matemática; se les señala como una variante del NaN de IEEE (artículo "Transreal number").

Fuentes: [Intel, casos especiales](https://www.intel.com/content/www/us/en/docs/programmable/683242/current/special-floating-point-cases.html) · [Transreales](https://en.wikipedia.org/wiki/Transreal_number) · [Keisler 1.5](https://math.libretexts.org/Workbench/Elementary_Calculus:_An_Infinitesimal_Approach_(Keisler)/01:_Real_and_Hyperreal_Numbers/1.5:_Infinitesimal,_Finite,_and_Infinite_Numbers)

## 5. Cuatro dualidades como antípodas

**Existe en parte.**

- **0, ∞, ±1, ±i como vértices de un octaedro en la esfera de Riemann,** con sus giros como transformaciones de Möbius dentro de SU(2) y los cuaterniones unitarios: Baez, "The binary octahedral group" (2021).
- **La antípoda de la esfera de Riemann es z ↦ −1/z̄,** con 0 e ∞ antípodas entre sí (Hitchman, *Geometry with an Introduction to Cosmic Topology*, 6.1). Lleva a la vez 0 ↔ ∞, 1 ↔ −1, i ↔ −i.
- **La conjetura "antípoda = −z y 1/z a la vez", en la esfera:** vale con 1/z̄, no con 1/z. −z compuesto con 1/z̄ da −1/z̄, la antípoda. −z compuesto con 1/z da −1/z, que deja quietos a i y −i (−1/i = i), así que no es la antípoda. Dos giros dan un giro, y la antípoda de S² invierte la orientación; hace falta la reflexión 1/z̄. Es un hecho estándar de geometría, no un hallazgo.
- **La cuarta dualidad (±0 y ±∞ como ejes propios en S³, con antípoda = opuesto):** no lo encontré. Busqué en Baez, Hopf, Penrose y Rindler (citados en Q21), blow-up orientado y geometría proyectiva orientada.
- **Pareja 0/∞ en álgebra:** el álgebra geométrica conforme representa el origen y el punto al infinito como dos vectores nulos n₀ y n∞, con n₀ · n∞ = −1 (derivado de sus definiciones). Trata 0 e ∞ como un par que se determina mutuamente.

Fuentes: [Baez](https://golem.ph.utexas.edu/category/2021/12/the_binary_octahedral_group.html) · [Hitchman 6.1](https://math.libretexts.org/Bookshelves/Geometry/Geometry_with_an_Introduction_to_Cosmic_Topology_(Hitchman)/06%3A_Elliptic_Geometry/6.01%3A_Antipodal_Points) · [Álgebra geométrica conforme](https://en.wikipedia.org/wiki/Conformal_geometric_algebra)

## 6. Un solo modelo que lo una todo

**Existe en parte** (corregido en la segunda y tercera pasada, 16 dic).

- Ceros e infinitos con tamaño y ángulo, con aritmética de campo: *ℂ y la esfera de Riemann no estándar (sección 3).
- 0 exacto con ángulo que se multiplica: el monoide ℝ≥0 × S¹ del blow-up orientado (sección 2).
- 0 exacto con dirección discreta en punto flotante: los cuatro ceros complejos de Kahan (sección 1).
- ∞ exacto con ángulo que se multiplica: DirectedInfinity y los infinitos complejos de Kahan (sección 1).

Lo que no encontré, buscando en todas esas fuentes, en SymPy, transreales y ruedas:

1. ~~0 y ∞ exactos con ángulo continuo en un sistema que también sume.~~ Encontrado en la cuarta pasada: el hipercuerpo de fases y ℙ ⋉ Γ (sección 6b).
2. **La lectura MGT:** el centro como foco, la flecha como forma, y sumar opuestos iguales como deformación que regresa al foco.

## 6b. La suma con principio (cuarta pasada, 16 dic)

Pregunta: ¿alguien define la suma de ceros e infinitos con dirección a partir de un principio, no por convención?

**Sí existe.** La da la teoría de hipercuerpos (*hyperfields*): cuando se guarda la dirección y se olvida el tamaño, la suma se vuelve el conjunto de todas las direcciones posibles del resultado.

| Sistema | Qué define | Suma de opuestos exactos | ¿De un principio? |
| --- | --- | --- | --- |
| IEEE 754 | ±0, ±∞ | +0 + (−0) = +0, salvo redondeo hacia −∞, que da −0; ∞ − ∞ = NaN | No: el estándar lo fija ("shall be +0 in all rounding-direction attributes except roundTowardNegative"), sin razón escrita |
| Mathematica | ∞ con ángulo | Direcciones distintas que no se definen sin ambigüedad: `Indeterminate` | No |
| Ruedas, transreales | ⊥ o Φ = 0/0 | ∞ − ∞ = Φ | Convención algebraica |
| Aritmética de intervalos (van Emden, 2002; sobre Hickey, Ju y van Emden, 2001) | Intervalos con extremos ±0 y ±∞ | Cada operación es la envolvente de todos los resultados posibles {x + y} | Sí: el conjunto de todos los resultados. Usa ±0 solo para escribir los extremos sin ambigüedad |
| Max-plus simetrizado (Plus; Akian, Gaubert, Guterman) | Signo ⊖ sin restar | a ⊖ a no es cero, es un elemento "equilibrado" a° | Sí: guarda que el máximo se alcanza dos veces |
| Hipercuerpo de signos (Krasner; Viro) | {0, +1, −1}: el signo de un real sin su tamaño | 1 + (−1) = {−1, 0, 1} | Sí: inducido de ℝ por x ↦ signo(x) |
| Hipercuerpo de fases (Viro; Baker y Bowler) | S¹ ∪ {0}: la dirección de un complejo sin su tamaño | x + (−x) = {0, x, −x}; si no son opuestas, el arco corto entre ellas | Sí: inducido de ℂ por z ↦ z/\|z\| |
| Extensión tropical de fases, ℙ ⋉ Γ (Maxwell y Smith, 2023) | Pares (dirección, tamaño) y un cero | Tamaños distintos: gana el mayor con su dirección. Tamaños iguales y direcciones opuestas: el resultado es el conjunto de todo lo más pequeño, con el 0 | Sí: es la imagen exacta de la suma de series de Hahn por la "valuación con fase", que respeta la suma |

**La más cercana a lo nuestro: ℙ ⋉ Γ.** Con series de Hahn, t es infinitesimal y t⁻¹ infinito, así que los pares (fase, tamaño) cubren ceros e infinitos con ángulo y con tamaño. La suma es la regla de las flechas: gana la más larga, y las opuestas iguales se cancelan. Lo que la cancelación deja no es un solo 0, sino todo lo más pequeño, porque el tamaño exacto se perdió. Es la hipótesis de Q22 (preguntas.md) con fuente: la suma falta o se vuelve un conjunto porque se olvidó el tamaño.

**Lo que sigue sin encontrar:** la imagen de esferas con el foco al centro y los signos en los polos, y la lectura MGT de la cancelación como deformación hacia el foco.

Busqué en: IEEE 754 (texto del estándar citado en el foro de Python), Kahan 1987, Mathematica, ruedas, transreales, aritmética de intervalos, max-plus simetrizado, hipercuerpos (Viro; Baker y Bowler), extensiones tropicales (Maxwell y Smith), series de Hahn y valuaciones.

Fuentes: [IEEE 754, cita](https://bugs.python.org/msg228356) · [van Emden, 2002](https://ar5iv.labs.arxiv.org/html/cs/0210015) · [Max-plus simetrizado](https://ar5iv.arxiv.org/html/1309.6298) · [Viro, charla](https://www.math.stonybrook.edu/~oleg/math/talks/HGtalk.pdf) · [Baker y Bowler](https://arxiv.org/pdf/1601.01204) · [Maxwell y Smith](https://arxiv.org/pdf/2309.17302)

## 7. Correspondencias con el MGT

| Pieza | MGT |
| --- | --- |
| Signo del cero (Kahan) | Registro del camino: recupera lo que la forma final "0" perdió (IN-02) |
| Blow-up orientado | Abrir un punto en sus direcciones: descubrir dentro de una forma |
| Compactificación radial | Fin como borde: el ∞ es el borde que cierra la forma |
| Hiperreales | El tamaño del infinito distingue formas que el límite confunde |
| Recta proyectiva | Juntar ±∞: pierde el signo (PR-14) |
| Antípoda −1/z̄ | Una sola transformación cruza las tres dualidades |
| Cusa | Precedente de que los opuestos coinciden al infinito |
| *ℂ en forma polar | Foco al centro; la forma tiene tamaño (radio) y dirección (ángulo) |
| Parte estándar | Deformar hacia el foco: lleva el halo al punto y pierde tamaño y ángulo (lectura propuesta, sin el sí de Dan) |
| Hipercuerpo de fases | Olvidar el tamaño vuelve la suma un conjunto: la pérdida se registra como indeterminación con forma |
| Órdenes en el borde (Melrose, Hardy) | El tamaño del infinito como exponente sobre un solo fin |

## 8. Huecos

- **H15:** respondido en la segunda pasada. Tamaños de infinito y borde a la vez existen como órdenes de crecimiento en el borde (Melrose, Hardy); como radios, en *ℂ, sin borde.
- **H16:** respondido. Un infinitesimal con ángulo opera en *ℂ; un 0 exacto con ángulo se multiplica en ℝ≥0 × S¹ y se suma en el hipercuerpo de fases, donde la suma de opuestos es un conjunto (sección 6b).
