# MGT: qué existe de la hiperesfera y sus operaciones

2026-12-17 · Dan · MGT v0.10

Investigación a fondo de lo construido con la representación "Hiperesfera con dirección". Marcas: **verificado** (fuente abierta), **lectura** (interpretación mía), **no encontrado** (dice dónde busqué; no afirma novedad). Complementa direccion.md, que ya cubre la mayor parte de la pregunta 1.

## 1. Cero e infinito con dirección

**Existe casi todo** (detalle y fuentes en direccion.md, secciones 1 a 6b).

- **Verificado:** +0 y −0 (IEEE 754; Kahan 1987). Kahan llama al signo del cero "an auxiliary variable that conveys one bit of information"; sirve para saber de qué lado se llegó a un corte.
- **Verificado:** ∞ con ángulo (Mathematica `DirectedInfinity`); 0 exacto con ángulo que se multiplica (blow-up orientado, monoide ℝ≥0 × S¹); ceros e infinitos con tamaño y ángulo (complejos no estándar *ℂ).
- **Verificado:** la suma con principio, no por convención: hipercuerpo de fases (Viro; Baker y Bowler) y ℙ ⋉ Γ (Maxwell y Smith, 2023). Dos opuestos iguales dan "todo lo más pequeño", no un solo 0, porque se olvidó el tamaño.
- **Verificado:** IEEE fija +0 + (−0) = +0 sin razón escrita. Ruedas y transreales no tienen ángulo.
- **No encontrado:** el foco al centro con los signos en los polos, y la cancelación leída como deformación hacia el foco.
- **Hueco posible para el MGT:** no la aritmética (ya existe), sino la lectura: qué transformación pierde el tamaño y cuál la dirección, y registrarlo.

## 2. Igualdad en dos niveles

**Existe, y bien formalizada.**

- **Verificado (Frege, "Sobre sentido y referencia", 1892):** "a = a and a = b are obviously statements of differing cognitive value". Las dos medianas que se cruzan en el mismo punto son el mismo punto "presentado" de dos maneras. https://ia803206.us.archive.org/10/items/OnSenseAndReference/Frege%20-%20On%20Sense%20and%20Reference.pdf
- **Lectura:** referencia ~ foco, sentido ~ forma. Es el antecedente más directo de "mismo foco, distinta forma".
- **Verificado (IEEE 754):** ya es igualdad en dos niveles. La comparación normal dice "−0 and +0 compare as equal"; el orden total (totalOrder) pone −0 antes que +0. Kahan: "+0 = −0, so the ambiguity is benign". https://homes.cs.washington.edu/~ztatlock/599z-17sp/papers/branch-cuts-kahan-87.pdf
- **Verificado (teoría de tipos):** igualdad por definición (a ≡ b) e igualdad por demostración (a = b); la igualdad observacional "reflects the observable behaviour of values rather than their construction". https://people.cs.nott.ac.uk/psztxa/publ/obseqnow.pdf
- **Verificado:** setoides (cada conjunto trae su propia igualdad, nLab); principio de equivalencia en categorías (una definición que no respeta la equivalencia se llama "evil", nLab).
- **Verificado (Leibniz):** "there cannot be numerical difference without extra-numerical difference" (SEP). Como 1/x distingue a −0 de +0, para Leibniz no son el mismo objeto.
- **"Parte verdadera, parte falsa" (verificado, SEP "Many-Valued Logic"):** Łukasiewicz (tercer valor = posible), Kleene (ni verdadero ni falso), Belnap (verdadero, falso, ninguno, ambos), difusa (grados).
- **Lectura:** lo de −0 y +0 no es "ambos" ni un grado. Es una pareja de respuestas, cada una sí o no: igual en el foco, distinto en la forma. Mezclar los dos niveles en una sola respuesta es justo lo que produce el "ambos".
- **Hueco posible:** declarar en cada isología en qué nivel vale (foco, forma, cuál atributo). Todas las tradiciones lo hacen por separado; no encontré una que lo haga sobre la línea foco ↔ forma.

## 3. Hopf, la fase que no se ve y la vuelta en 4D

**Es real y no es nuevo** (Hopf, 1931).

- **Verificado:** S¹ → S³ → S². Cada punto de la esfera de Riemann es un círculo entero en la hiperesfera; lo que Riemann no ve es la fase común e^{iφ}. Lyons, Math. Magazine 76(2), 2003; Urbantke 2003. https://users.fuw.edu.pl/~suszek/pdf/Urbantke2003.pdf
- **Verificado (esfera de Bloch):** los estados de un qubit son S³; la esfera de Bloch es S³ sin la fase global, que no se puede medir.
- **Verificado, y es lo importante:** lo que gira la fibra al recorrer un lazo cerrado sí se mide (fase geométrica, Berry): para espín ½ es −Ω/2, con Ω el ángulo sólido; con neutrones se midió −0,51(1)·Ω. https://arxiv.org/pdf/0812.3757 · https://arxiv.org/pdf/1912.12596
- **Lectura:** lo que la hiperesfera ve y Riemann no es real y está medido. La fase de un estado suelto no se ve; la de un recorrido cerrado sí.
- **Por qué la vuelta en 4D es distinta (verificado):** un giro de ángulo θ en 3D es el cuaternión cos(θ/2) + sen(θ/2)·eje. Al girar 360° en 3D, el punto de la hiperesfera solo recorre media vuelta, de 1 a −1; vuelve a 1 a los 720°. Medido con neutrones: Rauch y otros, Phys. Lett. 54A (1975); Werner y otros, PRL 35, 1053 (1975). https://faculty.cst.temple.edu/~tuf43817/PHYS5701/PhysRevLett.35.1053.pdf
- **Verificado:** sí tiene que ver con el giro en 4D. Multiplicar por un cuaternión gira ℝ⁴ en dos planos a la vez (rotación isoclínica). El giro 3D qpq⁻¹ combina uno por la izquierda y uno por la derecha. https://en.wikipedia.org/wiki/Rotations_in_4-dimensional_Euclidean_space
- **Corrección (lectura):** la hiperesfera no cuenta vueltas. Solo distingue par de impar: una vuelta (−1) es distinta de dos (+1), pero dos son iguales a cero. Contar vueltas exige guardar el ángulo aparte (lo que hace el conteo de inversiones del artefacto).

Dos pérdidas distintas, que conviene no confundir:

| Paso | Qué se pierde | Cuánto |
| --- | --- | --- |
| S³ → SO(3) (q y −q iguales) | si se dio una vuelta o dos | 1 bit |
| S³ → S² (Hopf, Riemann, Bloch) | el círculo entero de la fase | un ángulo |
| Proyección estereográfica S³ → ℝ³ | nada, salvo un punto | 0 |

**Hueco posible:** ninguno en la matemática. Para el MGT es un caso limpio de pérdida de información entre dimensiones, con camino de recuperación conocido (guardar la fase, medir el recorrido).

## 4. Conmutación como isología

**Existe: la conmutación es un isomorfismo con nombre.**

- **Verificado (nLab, categoría monoidal trenzada):** el intercambio x ⊗ y → y ⊗ x es un isomorfismo "called the braiding". Si cambiar dos veces no tiene efecto, la categoría se llama simétrica. https://ncatlab.org/nlab/show/braided+monoidal+category
- **Verificado:** la simetría es estructura añadida, no una propiedad. Un mismo sistema puede tener dos intercambios distintos, uno trivial y otro con signo (superespacios). https://ncatlab.org/nlab/show/symmetric+monoidal+category
- **Verificado (Eckmann–Hilton):** si dos maneras compatibles de componer tienen unidad, coinciden y la composición es conmutativa. https://ncatlab.org/nlab/show/Eckmann-Hilton+argument
- **Verificado:** en el grupo de trenzas de dos hebras, cruzar dos veces nunca regresa; al olvidar el cruce, las trenzas caen en permutaciones. https://ncatlab.org/nlab/show/braid+group
- **Verificado, sin conmutación:** cuaterniones (i² = j² = k² = ijk = −1, Hamilton 1843; de ahí ij = k, ji = −k); ordinales, 3 + ω = ω y ω + 3 ≠ ω. https://en.wikipedia.org/wiki/Ordinal_arithmetic
- **Lectura:** Dan lo lee bien. a + b = b + a es una isología entre dos órdenes, y puede llevar un signo, como ij = −ji.
- **No encontrado:** una fuente que una la trenza con los 720°. Las dos vueltas corresponden al caso simétrico con signo, no a la trenza general. No hay que afirmarlo.

## 5. Capas: foco, forma semiótica, forma matemática

**Existe en piezas sueltas.**

- **Términos originales (verificado).** "Forma y significado" mezcla a dos autores:
  - Saussure: significante (imagen acústica) y significado (concepto); el lazo es arbitrario. https://www.umsl.edu/~gradyf/theory/CourseinGeneralLinguistics.htm
  - Hjelmslev: plano de expresión y plano de contenido, cada uno con forma y sustancia, sobre un *purport* (materia). "Forma" es suya.
  - Peirce: representamen, objeto (inmediato y dinámico) e interpretante (inmediato, dinámico, final). https://plato.stanford.edu/archives/fall2011/entries/peirce-semiotics/
- **Verificado (Hjelmslev, *Prolegomena*, trad. Whitfield, Wisconsin, 1961/1963, vía fuentes secundarias; no abrí el original):** el purport (en danés *mening*) es "the amorphous 'thought-mass'" (p. 52), "unformed... simply susceptible to formation" (p. 76), y la forma cae sobre él "as an open net casts its shadow down on an undivided surface" (p. 57). Busca "an algebra of language operating with unnamed entities" (p. 79). Páginas 52, 76 y 79: https://literariness.org/2018/03/19/key-theories-of-louis-hjelmslev/ · p. 57: Taverniers (2008) y https://steinea.ca/2017/07/31/hjelmslev/
- **Lectura:** es lo más cercano al fondo. Dos diferencias reales: el purport solo existe como materia de una forma, y en Hjelmslev las entidades sin nombre están en la forma, no antes; en el MGT el foco sin nombre va antes de la forma. El orden está invertido.
- **Verificado (Rotman):** el cero va de "number among numbers" a "meta-sign initiating the activity of the counting subject". Sus tres capas (Person, Subject, Agent) son de quien hace matemáticas, no del signo; las expone en "Toward a Semiotics of Mathematics" (*Semiotica* 72, 1988: 1–35) y en "The Technology of Mathematical Persuasion" (en Lenoir, ed., *Inscribing Science*, Stanford, 1998: 55–69). https://web.stanford.edu/class/history34q/readings/Rotman/Rotman_Metasubject.html (cero) · https://web.stanford.edu/class/history34q/readings/Rotman/Rotman_MathPersuasion.html (capas)
- **Verificado (Peirce):** "All necessary reasoning is diagrammatic"; la forma matemática es un ícono de relaciones.
- **Verificado (Goguen y Burstall, instituciones):** notación, modelos y una relación de satisfacción; su condición es "the invariance of truth under change of notation". https://cseweb.ucsd.edu/~goguen/projs/inst.html
- **Verificado (Goguen, semiótica algebraica, 1999):** un morfismo semiótico traduce un sistema de signos a otro, puede ser parcial y preserva primero niveles, luego prioridades, luego atributos. https://cseweb.ucsd.edu/~goguen/papers/sm/node5.html
- **Lectura:** Goguen es lo más cercano a "relaciones entre forma semiótica y forma matemática", y sus morfismos parciales miden qué se pierde al pasar de un sistema a otro.
- **Verificado (Spencer-Brown):** "We take as given the idea of distinction and the idea of indication"; dejar el signo vacío "nameless and empty" (ed. alemana, 1999). Kauffman: la re-entrada da valores imaginarios, i = −1/i. https://homepages.math.uic.edu/~kauffman/Eigenform.pdf
- **No encontrado:** nadie que junte las tres capas con 0 e ∞ como formas primarias de un foco sin atributos. Busqué en SEP, Goguen, Rotman y Kauffman.
- **Hueco posible:** este es el más prometedor. Un mapeo para revisar con definiciones originales: fondo ~ purport, foco ~ objeto dinámico, forma semiótica ~ expresión o representamen, forma matemática ~ forma del contenido o modelo, isología ~ morfismo semiótico.

## 6. Campo magnético de la Tierra

**Corregido en la segunda pasada (sección 9):** no hay trabajo revisado que lo proponga, pero sí piezas reales que acercan la idea.

- **Verificado:** más del 90 % del campo terrestre es el campo principal de la geodinamo, aproximado por un dipolo inclinado unos 10°. https://www.ncei.noaa.gov/products/geomagnetism-frequently-asked-questions
- **Lectura:** las líneas de un dipolo están en planos y no se enlazan entre sí (helicidad cero). Las fibras de Hopf se enlazan todas. El dipolo no es la imagen de una fibración de Hopf, y que la Tierra sea esfera no basta.
- **No encontrado:** ninguna fuente que describa el campo terrestre como una esfera 4D desdoblada. Busqué en NOAA, GFZ, hopfiones y helicidad magnética.
- **Lo que sí existe (verificado):**
  - El monopolo magnético de Dirac es la fibración de Hopf (Ryder, J. Phys. A 13, 437, 1980). Es el vínculo real más fuerte, pero la Tierra no tiene monopolo.
  - Luz anudada: Rañada (1989); Kedia, Bialynicki-Birula, Peralta-Salas e Irvine (2013), soluciones de Maxwell cuyas líneas son fibras de Hopf. https://arxiv.org/pdf/1302.0342
  - Hopfiones magnéticos observados en materiales (Kent y otros, Nat. Commun. 2021); ahí lo anudado son los espines, no las líneas del campo.

## 7. Cómo se ven = y ≠

Cinco maneras que ya existen:

1. **Camino (verificado, libro de HoTT):** = es una línea entre dos puntos; ≠ es que esa línea no puede existir. Dos caminos distintos entre los mismos puntos son "igual, de otra manera". https://ncatlab.org/nlab/show/identity+type
2. **Diagonal (verificado, nLab):** = es la diagonal de X × X; ≠ es todo lo que queda fuera.
3. **Pegar (lectura):** = pega puntos en una sola clase y pierde información; ≠ los deja separados.
4. **Frontera (verificado, Spencer-Brown):** ≠ es trazar una distinción; = es que dos marcas se condensan en una.
5. **Hebras (lectura):** la conmutación se dibuja como dos hebras que se cruzan; en el caso trenzado, cruzar por arriba o por abajo no da lo mismo, y ahí se ve la isología.

**Lectura:** para la hiperesfera, = en el foco sería el mismo centro; = en la forma, la misma flecha. Dibujar los dos niveles por separado evita el error que Frege y Kahan ya resolvieron.

## Resumen de huecos posibles

| Hueco | Estado |
| --- | --- |
| Aritmética de 0 e ∞ con dirección | Ya existe (ℙ ⋉ Γ, *ℂ) |
| Igualdad en dos niveles | Ya existe por separado; falta sobre foco ↔ forma |
| Fase que Riemann no ve | Real, conocida y medida |
| Conmutación como isología | Ya existe (trenza) |
| Capas foco, forma semiótica, forma matemática | Piezas sueltas; el más prometedor |
| Campo terrestre 4D | Nadie lo publicó; hipótesis abierta sobre el núcleo (sección 9) |

---

# Segunda pasada (17 dic, respuesta de Dan)

## 8. La trenza: quién la pensó y si aplica

- **Verificado (Artin, "Theory of Braids", Annals of Math. 48, 1947, original abierto):** "By a braid string we mean a curve that has precisely one point of intersection with each plane z = a"; una trenza es un conjunto de n cuerdas "without intersections". Antes: "Theorie der Zöpfe", Abh. Math. Sem. Hamburg 4 (1925). https://webhomes.maths.ed.ac.uk/~v1ranick/papers/artinbraids.pdf
- **Verificado, solo en fuente secundaria:** Hurwitz (1891) ya la tenía implícita en su trabajo de monodromía. https://en.wikipedia.org/wiki/Braid_group
- **Verificado (Joyal y Street, "Braided Monoidal Categories", 1986, original abierto):** "A braiding for V consists of a natural family of isomorphisms c_AB: A⊗B → B⊗A"; "A symmetry is exactly a braiding which also satisfies the symmetry condition" (cambiar dos veces da la identidad). https://ncatlab.org/nlab/files/JoyalStreet-BraidedMonoidal.pdf
- **No encontrado:** el texto de Mac Lane 1963 ("Natural Associativity and Commutativity"); solo su ficha.
- **Verificado, física:** en 3 dimensiones o más, intercambiar dos partículas es simétrico y da solo +1 (bosones) o −1 (fermiones); en 2 dimensiones es una trenza y da cualquier fase (aniones). Leinaas y Myrheim (1977); Wilczek (1982): "I will call them generically anyons." https://users.fuw.edu.pl/~pzdybel/WilczekAnyon.pdf
- **Verificado (Baez, divulgación):** intercambiar dos partículas idénticas y girar una 360° "must have the same effect on the phase". https://math.ucr.edu/home/baez/spin_stat.html
- **Verificado:** los cuaterniones son el álgebra de Clifford Cl₀,₂, y esas álgebras tienen signo al intercambiar (superálgebras). https://en.wikipedia.org/wiki/Clifford_algebra
- **Lectura:** ij = −ji es un intercambio con signo, que es simétrico (dos cambios dan +1), no una trenza en sentido estricto. La trenza estricta aparece cuando importa el camino del intercambio, en 2D.

**Hipótesis de correspondencia propuesta (sin el sí de Dan):** conmutar es una isología explícita c: A⊗B → B⊗A (Joyal y Street). Si hacerla dos veces devuelve el inicio, es simétrica, con signo ±1, como en 3D (Leinaas y Myrheim); si no, es trenzada, como en 2D (Wilczek). En la hiperesfera, ij = −ji es un signo de este tipo, y el signo de la vuelta de 360° se corresponde con el del intercambio por la relación espín–estadística.

**Sería exagerar:** que los cuaterniones "son" una trenza, que el espín sale de las trenzas o que la hiperesfera produce aniones.

## 9. Campo terrestre y esferas 4D (búsqueda a fondo)

**Propuesto:**
- **Dipolo como geometría de una dimensión más (verificado):** en Kaluza y Klein el electromagnetismo es geometría de una quinta dimensión, hoy "a gauge theory on a fiber bundle, the circle bundle, with gauge group U(1)". El monopolo de Kaluza–Klein (Sorkin; Gross y Perry, 1983) tiene, fuera del centro, "a multiple of the complex Hopf fibration". Existe un dipolo de Kaluza–Klein: "made out of monopole, anti-monopole pair". https://ncatlab.org/nlab/show/Kaluza-Klein+monopole · https://ar5iv.labs.arxiv.org/html/1907.12278
- **Dipolo como imagen de un campo uniforme (verificado, Li y Wang 2026):** la electrodinámica sin fuerza es "invariant under Möbius transformations", y una inversión lleva líneas paralelas a "a standard dipole solution". https://arxiv.org/html/2602.22262
- **Especulativo, sin revisión:** un texto de divulgación (Folgers, 2023) dice que "we only see a projection of the real magnetic field, which exists in four dimensions", sin matemática verificable. https://chrisfolgers.substack.com/p/the-magnetic-monopole

**Aceptado:**
- Por fuera, el campo terrestre es casi un dipolo (NOAA).
- **Verificado:** por dentro no. "Toroidal fields are confined to the core and are not detectible at the Earth's surface" (Recursos Naturales Canadá); en la simulación de Glatzmaier y Roberts el campo es dipolar fuera "but much more complicated in the core". Shebalin (2021): "without magnetic helicity there is no dipole field". https://geomag.nrcan.gc.ca/mag_fld/fld2-en.php · https://www.mdpi.com/2311-5521/6/3/99

**No encontrado:** ningún trabajo revisado que diga que el campo terrestre es una o varias hiperesferas proyectadas, ni que las líneas del dipolo sean fibras de Hopf. Busqué en NOAA, GFZ, arXiv, literatura de hopfiones, helicidad, Kaluza–Klein, viXra y ResearchGate.

**Lectura:**
- Las líneas del dipolo exterior no son círculos (r = r₀ sen²θ), así que no son proyección estereográfica de círculos de la hiperesfera.
- Dentro del núcleo hay parte toroidal y helicidad, es decir, líneas que se enroscan y se enlazan, que es lo que define a Hopf. Que esa estructura interior se describa con Hopf es una **hipótesis abierta que nadie ha publicado**, no una idea refutada.

## 10. Por qué esto toca la cuántica

- **Verificado:** la misma esfera de Riemann es la esfera de Bloch del qubit y el cielo de un observador en relatividad: las transformaciones de Lorentz actúan en la esfera celeste "precisely" como transformaciones de Möbius, y SL(2,ℂ), el grupo de los espinores, es "a double covering" del grupo de Lorentz (Penrose, 1959; Oblak). https://arxiv.org/pdf/1508.00920 · https://math.ucr.edu/home/baez/physics/Relativity/SR/penrose.html
- **Verificado (Geroch 1968):** para que haya electrones en un espacio-tiempo curvo hace falta estructura de espín: "M has a spinor structure if and only if there exists on M a global system of (orthonormal) tetrads". https://ncatlab.org/nlab/files/Geroch-SpinorStructureI.pdf
- **Verificado:** Sciama (1962) vio que el espacio-tiempo necesita torsión "to accommodate spinor fields". https://ar5iv.arxiv.org/html/0907.0934
- **Verificado, programas reales de gravedad cuántica:** twistores (Penrose, 1967) buscan unir cuántica y relatividad desde espinores; la gravedad de lazos usa "real SU(2) connections" y redes "labelled by spins", con áreas proporcionales a √(j(j+1)). https://ar5iv.arxiv.org/html/gr-qc/9709058
- **Lectura:** la hiperesfera es SU(2), el objeto que usan esos programas. Es una correspondencia legítima para guardar como hipótesis. Sería exagerar decir que el modelo ya une gravedad y cuántica, o que la fase que pierde Hopf "es" la gravedad.

## 11. ∞ − ∞ y 0 · ∞

| Sistema | ∞ − ∞ | 0 · ∞ |
| --- | --- | --- |
| Límites | Indeterminado (una de siete formas, MathWorld) | Indeterminado |
| Recta real extendida | "undefined" | Indefinido; en teoría de la medida se fija 0 · ∞ = 0 por convención |
| IEEE 754 | NaN | NaN (Goldberg, tabla D-3) |
| Mathematica | `Indeterminate`; con direcciones, "the result depends on the directions" | No verifiqué la salida (es imagen) |
| Hiperreales (tamaño y dirección) | H − H = 0; (H + 1) − H = 1 | H · (1/H) = 1; H · (1/H²) infinitesimal |
| Hipercuerpo de fases (solo dirección) | x + (−x) = {0, x, −x} | — |

Fuentes: https://mathworld.wolfram.com/IndeterminateForm.html · https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes.pdf · https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html · https://reference.wolfram.com/language/tutorial/IndeterminateAndInfiniteResults.html · https://ar5iv.arxiv.org/html/1601.01204

- **Lectura:** la dirección sola no fija el resultado: reduce la indeterminación a un conjunto de direcciones posibles. Lo que la fija es guardar también el tamaño.
- **Por qué conservar la dirección:** sin ella, ∞ − ∞ puede ser cualquier cosa; con ella, el resultado queda en {0, x, −x}. Se pierde menos información.
- **Para la representación:** dos ∞ opuestos que se encuentran deberían dibujarse como un conjunto de resultados, no como un punto, salvo que se guarde su tamaño.

## 12. Las fuentes originales

| Original | Qué pasó | Qué quedó |
| --- | --- | --- |
| Hopf 1931, Math. Ann. 104 | Springer pide inicio de sesión; el visor de Göttingen solo carga con JavaScript; la copia abierta de Edimburgo es un escaneo sin texto, y la red de este entorno no deja descargarlo para pasarle reconocimiento de texto (rechazo 403) | Sin cita textual; datos confirmados en EuDML |
| Berry 1984, Proc. R. Soc. A 392 | La Royal Society no responde a descargas automáticas; la copia en la página de Berry es escaneo y la red de este entorno la rechaza (403); otra copia tiene bloqueo contra bots, que no intenté evitar | **Resumen textual del autor**, vía Crossref (abajo) |
| Hjelmslev, *Prolegomena* | Tiene derechos de autor; la única copia legítima (archive.org) es préstamo con inicio de sesión; Google Books sin vista previa | **Conferencia original en inglés** de Hjelmslev (Biblioteca Real Danesa) |

- **Verificado (Berry, resumen):** "A quantal system in an eigenstate, slowly transported round a circuit C… will acquire a geometrical phase factor exp{iγ(C)} in addition to the familiar dynamical phase factor"; "γ(C) is calculated for spinning particles in slowly-changing magnetic fields". El resultado del ángulo sólido está en el cuerpo, que no pude leer. https://api.crossref.org/works/10.1098/rspa.1984.0023
- **Verificado (Hjelmslev, conferencia [1961], texto reconocido con errores):** "The purport is, then, in the general sense, the meaning involved in any statement"; "the substance is… the purport as far as it is subjected to a form". https://tekster.kb.dk/text/lh-texts-kapsel_052-shoot-workidacc-1992_0005_052_1961_0030.pdf
- **Para cerrar:** si Dan permite en este entorno los sitios webhomes.maths.ed.ac.uk y michaelberryphysics.wordpress.com, puedo intentar descargar los escaneos de Hopf y Berry; falta además una herramienta de reconocimiento de texto, que este entorno no tiene instalada. Hjelmslev necesita el libro.

# Tercera pasada (17 dic, respuesta de Dan)

Marcas: **Verificado** (abrí la fuente y cito), **Lectura** (mi interpretación), **No encontrado** (digo dónde busqué).

## 13. Qué es la fase (Dan, puntos 6 y 8)

**En matemática.** La fase de un número complejo es su ángulo: hacia dónde apunta la flecha desde el origen. *i* tiene fase 90°.
- Verificado: el argumento es "the angle between the positive real axis" y el número; "phase" es sinónimo. https://en.wikipedia.org/wiki/Argument_(complex_analysis)

**En una onda.** Es en qué punto de su ciclo va. Dos columpios que suben juntos están en fase; si uno sube mientras el otro baja, en antifase.
- Verificado: "an angle-like quantity representing the fraction of the cycle covered". https://en.wikipedia.org/wiki/Phase_(waves)

**Interferencia.** En la doble rendija lo que se ve depende de la diferencia de fase entre los dos caminos. Donde llegan desfasados media vuelta se cancelan: franja oscura.
- Verificado (Feynman III, §1-3): "δ is the phase difference", I₁₂ = I₁ + I₂ + 2√(I₁I₂) cos δ. https://www.feynmanlectures.caltech.edu/III_01.html

**Fase global y fase relativa (cuántica).**
- Global: multiplicar todo el estado por e^{iφ} no cambia ninguna medición. Es girar el mapa entero: las distancias entre ciudades no cambian.
  - Verificado (Feynman III, §6-3): "equal phase changes in all amplitudes have no physical consequence". https://www.feynmanlectures.caltech.edu/III_06.html
  - Verificado (Nielsen y Chuang, §1.2): "it has no observable effects". https://ncatlab.org/nlab/files/NielsenChuangQuantumComputation.pdf
- Relativa: la fase entre las partes del estado, como φ en (|0⟩ + e^{iφ}|1⟩)/√2. Esa sí se mide, y es la longitud en la esfera de Bloch.
  - Verificado: "only the relative phase between the coefficients … has any physical meaning". https://en.wikipedia.org/wiki/Bloch_sphere
- Geométrica (Berry): la fase que queda tras recorrer un ciclo cerrado; se observa. Ejemplo: el péndulo de Foucault gira su plano según el área que encierra el camino.
  - Verificado: "a phase difference acquired over the course of a cycle". https://en.wikipedia.org/wiki/Geometric_phase
- Lo que olvida Hopf: verificado, "The mapping from the unit 3-sphere … to the Bloch sphere is the Hopf fibration". Lectura: el círculo olvidado es la fase global.

**Penrose: la esfera del cielo y la del qubit son la misma (referencia guardada).**
- Verificado: Penrose, "The apparent shape of a relativistically moving sphere", *Proc. Camb. Phil. Soc.* 55(1):137–139, 1959, DOI 10.1017/s0305004100033776. https://scilit.com/publications/e783f4a34623ccc861cc09e6f4d37081 (texto original no abierto).
- Verificado (Baez): el cambio de lo que ve un viajero rápido "is given by a fractional linear transformation"; "a sphere will always photograph as a sphere"; "PSL2(C), the Lorentz group, and the Moebius group are all isomorphic". https://math.ucr.edu/home/baez/physics/Relativity/SR/penrose.html
- Verificado: los puntos de la recta proyectiva compleja son valores naturales para estados de espín y polarización, y la esfera de Riemann se propone como modelo de la esfera celeste (cita a Penrose, *Road to Reality*, pp. 428–430). https://en.wikipedia.org/wiki/Riemann_sphere
- Verificado: los estados de espín de proyección máxima a lo largo de una dirección forman una 2-esfera. https://arxiv.org/abs/1710.11326
- Lectura: con espín ½ eso es todo el espacio de estados. Cada estado puro es "espín arriba" en una sola dirección del espacio. La esfera del qubit es la esfera de direcciones. Para espín mayor no vale. https://arxiv.org/abs/1501.00693
- No encontrado: Penrose y Rindler vol. 1 y *Road to Reality* abiertos (busqué Cambridge Core, arXiv, páginas de Baez).

**Geroch 1968: por qué el espacio necesita estructura de espín.**
- Verificado: un espaciotiempo no compacto la tiene "if and only if there exists on M a global system of (orthonormal) tetrads"; un espinor "reverses its sign" al girar 360°. https://ncatlab.org/nlab/files/Geroch-SpinorStructureI.pdf
- Verificado: es un levantamiento a través de la doble cubierta Spin(n) → SO(n), con un obstáculo topológico (la clase w₂). https://en.wikipedia.org/wiki/Spin_structure
- En simple: cada giro tiene dos versiones (+ y −). Hay que elegir el signo en todo el universo sin que choque al cerrar el recorrido, como pintar una cinta. Si el espacio tiene una torcedura, no se puede, y no hay fermiones.

**Qué significa para el MGT (lectura).**
- La fase global es información que una forma no puede ver de sí misma. La fase relativa es la que aparece al comparar dos formas. Es decir: hay información que solo existe en la isología, no en cada forma sola. La interferencia es el ejemplo físico.
- Penrose muestra una correspondencia ya establecida entre dos sistemas: la geometría del cielo de un observador y los estados de un qubit son la misma esfera. Es el tipo de correspondencia que el MGT busca.
- Geroch muestra que la elección del signo (+q o −q) no es local: hay que hacerla coherente en todo el espacio. Para el MGT: la dirección en 4D no se puede fijar punto por punto; es una propiedad del conjunto.

## 14. Nombres en 4D (Dan, puntos 7 y 1.1)

Tu pregunta: en 3D los dos puntos se llaman polos y su cualidad polaridad; ¿cómo se llaman los dos puntos q y −q de la hiperesfera, y su cualidad?

| Nombre | Dónde se usa | Estado |
| --- | --- | --- |
| Hojas (*sheets*), cubierta de dos hojas | Topología | Verificado: "The open sets are called sheets" https://en.wikipedia.org/wiki/Covering_space |
| Levantamientos; transformación de cubierta (q ↦ −q) | Topología | Verificado, misma página |
| Signo del espinor | Física, Geroch | Verificado: "transforms to its negative when the space rotates through 360°" https://en.wikipedia.org/wiki/Spinor |
| *Orientation entanglement* | Misner, Thorne y Wheeler, *Gravitation*, pp. 1148–49 | Verificado https://en.wikipedia.org/wiki/Orientation_entanglement |
| Paridad fermiónica (−1)^F | Partículas y materia condensada | Verificado: "corresponds to a rotation by 2π" https://en.wikipedia.org/wiki/(%E2%88%921)F |
| Clase en π₁(SO(3)) = Z₂ | Matemática | Verificado: "the cyclic group of order 2" https://en.wikipedia.org/wiki/3D_rotation_group |

- Cuidado: "paridad" sola en física es la reflexión espacial (P), otra cosa. https://en.wikipedia.org/wiki/Parity_(physics)
- No encontrado: un nombre estándar para la cualidad, equivalente a "polaridad" (busqué *spinoriality*, *spinorial*; uso marginal).
- **Recomendación (lectura):**
  - Los dos puntos: **signo** (+q y −q).
  - Su cualidad: **paridad de vueltas**, siempre con el apellido, para no confundirla con P. Coincide con la paridad fermiónica y con Z₂.
  - **Vuelta** o **número de vueltas** para 2D, donde sí se cuentan vueltas enteras (sección 15). En español matemático: "índice" o "número de vueltas". https://es.wikipedia.org/wiki/%C3%8Dndice_(an%C3%A1lisis_complejo)

## 15. El papel de 2D (Dan, punto 21)

**Por qué la trenza estricta solo existe en 2D.**
- Verificado: "in three dimensions, exchanging particles twice cannot change their wavefunction"; en 2D el grupo de intercambios deja de ser el simétrico y es el de trenzas (Leinaas y Myrheim 1977; Wilczek 1982, "the phase … can take any value"). https://en.wikipedia.org/wiki/Anyon
- Ejemplo: en 3D dos cuerdas enredadas se desenredan pasando una por encima de la otra. Sobre una mesa no hay "encima", así que el enredo queda.

**La escalera de vueltas.**

| Espacio | Grupo | Qué recuerda un giro | Estado |
| --- | --- | --- | --- |
| 2D | SO(2), π₁ = Z | Todas las vueltas (1, 2, 3…) | Verificado https://en.wikipedia.org/wiki/Circle_group |
| 3D | SO(3), π₁ = Z₂ | Solo la paridad (par o impar) | Verificado (sección 14) |
| 4D: S³ = SU(2) | π₁ = 0 | Nada se queda enredado: todo lazo se deshace | Verificado: "SU(2) is simply connected" https://en.wikipedia.org/wiki/Special_unitary_group |

- Lectura: 2D cuenta vueltas, 3D guarda solo su paridad y en la hiperesfera todo lazo regresa. Al proyectar de la hiperesfera a 3D aparece la paridad; al bajar a 2D aparece la cuenta completa. Cada dimensión menor "recuerda" más vueltas, porque deja menos espacio para deshacerlas.
- Los anyones son reales. Verificado: Bartolomei et al., *Science* 2020 (fase φ = π/3 a ν = 1/3), https://arxiv.org/abs/2006.13157; Nakamura et al., *Nature Physics* 2020 (θ = 2π/3), https://arxiv.org/abs/2006.14115

## 16. Qué persiste y qué se pierde al cambiar de dimensión (Dan, punto 8.2)

**Sí se ha estudiado, pero repartido en varios campos.**
- **Teoría de categorías.** Un funtor olvida materia, estructura o propiedades (Baez, Bartels y Dolan 1998). Olvida solo propiedades si es pleno y fiel; a lo sumo estructura si es fiel; nada si es una equivalencia. Verificado: https://ncatlab.org/nlab/show/stuff,+structure,+property. Todo funtor conserva la composición: https://ncatlab.org/nlab/show/functor
  - Ejemplo: de grupos a conjuntos se olvida la operación (estructura); de grupos abelianos a grupos, solo una propiedad.
- **Topología (Hopf).** Verificado: la sucesión exacta larga de la fibración da "πi(S2) and πi(S3) are isomorphic whenever i is at least 3", y el mapa de Hopf genera π₃(S²) = Z. https://en.wikipedia.org/wiki/Homotopy_groups_of_spheres
  - Lectura: lo de orden 3 o más persiste intacto. La fase perdida no desaparece: cambia de lugar y reaparece abajo como π₂(S²) = Z.
- **Recubrimientos.** Lo local persiste; el grupo π₁ de arriba queda como subgrupo del de abajo. Verificado https://en.wikipedia.org/wiki/Covering_space. Lo perdido en S³ → SO(3) es un Z₂, que sobrevive como la transformación q ↦ −q.
- **Reducción dimensional (Kaluza–Klein).** Se queda el modo cero y se pierde la torre de modos masivos; la fase del círculo pequeño reaparece como carga eléctrica. Verificado https://en.wikipedia.org/wiki/Kaluza%E2%80%93Klein_theory
- **Tomografía (Radon 1917).** Una sombra pierde la profundidad; muchas sombras desde varios ángulos la recuperan. Verificado: "The inverse of the Radon transform can be used to reconstruct the original density from the projection data". https://en.wikipedia.org/wiki/Radon_transform. Es el ejemplo más claro de camino de recuperación.
- **Datos (Johnson y Lindenstrauss 1984).** Al proyectar a mucha menos dimensión, las distancias se conservan casi intactas. Verificado (enunciado) https://en.wikipedia.org/wiki/Johnson%E2%80%93Lindenstrauss_lemma
- **Homología persistente.** Estudia qué rasgos sobreviven al cambiar de escala. Verificado https://en.wikipedia.org/wiki/Persistent_homology

**No encontrado:** una teoría única de "qué persiste al cambiar de dimensión" (busqué en nLab y Wikipedia).

**Qué significa para el MGT (lectura).**
- La clasificación materia, estructura, propiedad ya da tres tipos de pérdida con definición precisa. Sirve para el registro de pérdidas del MGT.
- Radon da el patrón de recuperación: varias formas parciales reconstruyen la completa.
- El hueco (unir todo esto) es un lugar que el MGT podría ocupar. Sería útil si predice qué se pierde en un sistema nuevo antes de mirarlo.

## 17. De verdadero o falso a magnitud (Dan, punto 15)

- **Boole (1854).** Verificado: "the equation x² = x … has no other roots than 0 and 1"; propone un álgebra en que los símbolos "admit indifferently of the values 0 and 1, and of these values alone"; y estas leyes "form also the basis of a theory … of Probabilities". https://www.gutenberg.org/files/15114/15114-pdf.pdf
- **Łukasiewicz.** Verificado: "a continuum of truth values represented by the real unit interval [0, 1]"; ¬x = 1 − x; "truth comes in degrees". https://plato.stanford.edu/entries/logic-manyvalued/
- **Zadeh (1965).** Verificado: la pertenencia "assigns to each object a grade of membership ranging between zero and one". https://apps.dtic.mil/sti/pdfs/AD0608981.pdf
- **Cox y Jaynes.** Verificado: la probabilidad "include[s] deductive logic as a special case". https://en.wikipedia.org/wiki/Cox%27s_theorem
- **Lawvere (1973), lo más relevante.** Verificado:
  - "I noticed the analogy between the triangle inequality and a categorical composition law."
  - "interprets 'true' as zero distance or 'already achieved' but interprets 'false' as infinite distance or 'unattainably expensive'."
  - "infinite distance corresponds to a vacuous hom-set."
  - https://tac.mta.ca/tac/reprints/articles/1/tr1.pdf ; https://ncatlab.org/nlab/show/Lawvere+metric+space
- **Ejemplo.** Pregunta de sí o no: "¿se puede ir de A a B?". Pregunta de magnitud: "¿cuánto cuesta ir de A a B?". Lawvere muestra que la segunda es la primera con más valores: costo 0 es "sí, ya estás"; costo ∞ es "no, imposible".
- **Para el MGT (lectura).** Tu idea de "magnitud = verdadero o falso que puede volverse cantidad" es lo que Lawvere formalizó, y sus dos extremos son 0 e ∞, las dos formas primarias del MGT. Ojo: el orden va al revés de lo intuitivo (0 es lo más verdadero). Va a la auditoría de definiciones.

## 18. "Forma": Hjelmslev y su historia (Dan, puntos 17.2 y 17.3)

**Hjelmslev.**
- Saussure, *Cours* (1916), parte II, cap. IV. Verificado: "cette combinaison produit une forme, non une substance" (p. 157), y la lengua trabaja "entre deux masses amorphes" (pensamiento y sonido). https://fr.wikisource.org/wiki/Page:Saussure_-_Cours_de_linguistique_g%C3%A9n%C3%A9rale,_%C3%A9d._Bally_et_Sechehaye,_1971.djvu/158. "la langue est une forme et non une substance" (p. 169), verificado en fuente secundaria: https://boris.unibe.ch/96327/1/shsconf_cmlf2016_05004.pdf
- Hjelmslev, conferencia de 1961. Verificado (escaneo con errores): la forma se define "por sus funciones lingüísticas, y por nada más"; la sustancia la "manifiesta"; la forma es la constante y la sustancia la variable. https://tekster.kb.dk/text/lh-texts-kapsel_052-shoot-workidacc-1992_0005_052_1961_0030.pdf
- *Prolegomena* (1943; inglés 1953). Verificado de forma indirecta (cita con páginas): el sentido sin forma (*purport*, danés *mening*) es "an amorphous mass"; "the same handful of sand that is formed in quite different patterns"; la sustancia aparece "by the form's being projected on to the purport, just as an open net casts its shadow down on an undivided surface". https://blogit.utu.fi/landd/?p=2490
- "La stratification du langage" (1954). Verificado vía Taverniers: "la double distinction entre forme et substance et entre contenu (signifié) et expression (signifiant)". https://core.ac.uk/download/55798281.pdf. No encontrado: el original de 1954 abierto.
- En una línea: **sentido sin forma** = masa amorfa; **forma** = la red constante de relaciones; **sustancia** = la manifestación concreta. Cada plano (expresión y contenido) tiene su forma y su sustancia.

**Historia anterior (verificado salvo donde digo).**
- **Homero:** *morphē* ya aparece en la *Odisea* para el poder de "dar forma a las palabras". https://atlas.perseus.tufts.edu/dictionaries/entry/urn:cite2:scaife-viewer:dictionary-entries.atlas_v1:middle-liddell.perseus-eng2-n21590
- **Śatapatha Brāhmaṇa 11.2.3.4:** nombre y forma son "the two great forces of the Brahman". https://sacred-texts.com/hin/sbr/sbe44/sbe44013.htm
- **Bṛhadāraṇyaka Upaniṣad 1.4.7:** "This (universe) was then undifferentiated. It differentiated only into name and form" (*nāmarūpa*). https://www.wisdomlib.org/hinduism/book/the-brihadaranyaka-upanishad/d/doc117939.html
- **Anaximandro (s. VI a. C.):** el *apeiron*, "that which has no boundaries", del que se separan los opuestos. https://iep.utm.edu/anaximan/
- **Filolao (s. V a. C.):** la naturaleza se ajusta "out of things which are unlimited and … limiting"; la forma es límite y ajuste medible con números. https://plato.stanford.edu/ENTRIES/philolaus
- **Platón:** las Formas "exist outside of space and time". https://plato.stanford.edu/ENTRIES/plato-metaphysics/
- **Aristóteles:** forma y materia; "A thing's form is its definition or essence"; causa formal. https://plato.stanford.edu/ENTRIES/form-matter/
- **Budismo:** en SN 12.2, nombre = sensación, percepción, intención, contacto y atención; forma = los cuatro grandes elementos. https://dhammatalks.org/suttas/SN/SN12_2.html. *Sūtra del Corazón*: "rūpaṁ śūnyatā, śūnyataiva rūpaṁ" (la forma es vacío, el vacío es forma). https://www.ancient-buddhist-texts.net/Texts-and-Translations/Short-Pieces-in-Sanskrit/Prajnaparamita-Hrdaya.htm
- **Nāgārjuna, MMK cap. 4:** "Apart from the cause of form, form is not perceived. Apart from 'form', the cause of form also does not appear." (trad. Batchelor) https://leighb.com/VfromC.htm. No encontrado: la traducción de Garfield abierta.
- **Kant:** lo que corresponde a la sensación es la materia; lo que ordena lo diverso en relaciones es "the form of appearance". https://web.stanford.edu/class/history34q/readings/Kant/CritiqueAesthetic.html
- **Goethe:** "Morphologie is the science of form" (Goethe-Lexicon). https://goethe-lexicon.pitt.edu/GL/article/view/38. No encontrado: el pasaje de 1817 (el sitio de Milán me bloqueó).
- **Spencer-Brown (1969):** "a universe comes into being when a space is severed"; "We take therefore the form of distinction for the form." https://homepages.math.uic.edu/~kauffman/Laws.pdf

**Quién fue primero (lectura).** Como palabra griega, Homero. Como concepto con nombre, el par nombre y forma de los Brāhmaṇa y las Upaniṣad (fechas que no verifiqué, aprox. s. VIII–VI a. C.) es tan temprano como Anaximandro o más. Forma y materia como doctrina, Aristóteles.

**Correspondencias con foco, forma y fondo (lectura).**
- La más cercana: BU 1.4.7. Un fondo indiferenciado que se diferencia en nombre y forma. Cuidado: en el budismo, "nombre" es la parte mental, no una palabra.
- *Apeiron*: un origen sin límites ni cualidades. Paralelo fuerte al fondo nunca definido.
- Hjelmslev: el sentido sin forma como fondo, la forma como red constante, la sustancia como manifestación.
- Spencer-Brown: el foco como distinción sobre un espacio no marcado.
- *Sūtra del Corazón* y Nāgārjuna: impiden que forma y fondo se vuelvan dos cosas; se definen uno por el otro.

## 19. Kaluza–Klein y el dipolo (Dan, punto 22)

**Cómo una dimensión más hace aparecer el electromagnetismo.**
- Verificado (Kaluza 1921, traducción): "we are certainly free to consider our space-time to be a four-dimensional part of R5"; pone el potencial electromagnético en las componentes de la métrica que tocan la quinta coordenada, y la curvatura da "the basic electromagnetic equations". https://arxiv.org/abs/1803.08616
- Verificado (Klein 1926, *Nature* 118:516): el espacio de cinco dimensiones está "closed in the direction of x⁰ with a period l"; lo liga a que la carga sea "always a whole multiple of the electronic charge". https://scispace.com/pdf/the-atomicity-of-electricity-as-a-quantum-theory-law-4va2fg3tn1.pdf
- Verificado (Overduin y Wesson 1997): "the central miracle of Kaluza-Klein theory"; y se dejó la idea porque "the charge-to-mass ratio of the higher modes did not match that of any known particles". https://arxiv.org/abs/gr-qc/9805018
- **Ejemplo.** Una manguera vista de lejos parece una línea; de cerca es un tubo. Kaluza–Klein pone un circulito diminuto en cada punto del espacio-tiempo. Las ecuaciones de Einstein en 5D se separan en dos partes: la gravedad de siempre y las de Maxwell. La carga es cuánto gira algo alrededor del circulito; como el círculo es cerrado, solo caben vueltas enteras, y por eso la carga viene en unidades.

**El dipolo.**
- Verificado: el monopolo de Kaluza–Klein (Sorkin 1983; Gross y Perry 1983) tiene lejos del centro un haz de círculos de la forma S³ → S², "a multiple of the complex Hopf fibration". https://ncatlab.org/nlab/show/Kaluza-Klein+monopole
- Verificado: "The dipole configuration is made out of monopole, anti-monopole pair". https://arxiv.org/abs/1907.12278
- Verificado: el monopolo de Dirac tiene la estructura de la fibración de Hopf. https://en.wikipedia.org/wiki/Hopf_fibration
- **Tu pregunta: "¿el dipolo es una geometría de una dimensión más, como nos acaba de pasar?"** En Kaluza–Klein, sí. El campo magnético no es una sustancia aparte: es cuánto se tuerce el circulito escondido al moverte. Al rodear un monopolo, el circulito queda girado exactamente una vez (Hopf). El dipolo es un +1 junto a un −1. Se parece a lo nuestro: vemos en 3D algo completo en una dimensión más, y la proyección pierde la torsión.
- Cuidado: Kaluza–Klein es una teoría sin confirmación experimental; el electromagnetismo de siempre no la necesita.

## 20. Núcleo terrestre: helicidad y Hopf (Dan, punto 23)

**Lo que te quería decir.** Dentro del núcleo, las líneas del campo magnético están enlazadas, como los aros de un llavero. La cantidad que mide cuánto se enlazan se llama helicidad. La fibración de Hopf es el ejemplo más puro de círculos enlazados: cada par de círculos se enlaza una vez. Nadie ha descrito el núcleo como una fibración de Hopf, pero las piezas para pensarlo existen.

- Verificado (Parker 1955): los remolinos generan "from the toroidal field, loops of flux in the meridional plane". En simple: la rotación estira el campo en anillos que rodean el eje; los remolinos los tuercen en lazos de norte a sur. https://adsabs.harvard.edu/pdf/1955ApJ...122..293P
- Verificado: la helicidad tiene "a topological interpretation as a measure of linkage and/or knottedness" (Moffatt 1969). https://en.wikipedia.org/wiki/Hydrodynamical_helicity. El original está tras muro de pago.
- Verificado: la helicidad magnética es "a continuous generalization of the topological concept of linking number", y en los dinamos su conservación "constrains the growth of large-scale fields". https://en.wikipedia.org/wiki/Magnetic_helicity
- Verificado (Arnold 1974): el invariante asintótico de Hopf "describes the ″helicity″ of the field, i.e., the mean asymptotic rotation of the phase curves around each other". https://link.springer.com/chapter/10.1007/978-3-642-31031-7_32. O sea: helicidad = invariante de Hopf, ya establecido.
- Verificado (Wei 2010): en el geodinamo el efecto que tuerce el campo "is induced by helical wave but not helical flow as in the solar dynamo". https://arxiv.org/abs/1008.0309
- Verificado (Smiet et al.): en plasmas se forman campos con estructura de Hopf, "a curious resemblance between the structure of the Hopf fibrations and the fields observed here". https://arxiv.org/abs/1507.08780
- **No encontrado:** un trabajo que describa el geodinamo o el ciclo solar como fibración de Hopf. Busqué "Hopf" con "dynamo", "geodynamo", "solar", "corona", "flux tube" y "Earth's core".
- **Ejemplos.** Una liga torcida y luego estirada: la torsión no se va, se convierte en vueltas. Eso hace el núcleo con el campo: la torsión se conserva y se reparte entre anillos y lazos.
- **Para el MGT (lectura).** Hay tres cosas: helicidad = Hopf (aceptado), plasmas con forma de Hopf (observado) y el núcleo enlazando anillos y lazos (aceptado). La unión de las tres es un hueco abierto. Cuidado: el núcleo no es S³ y su helicidad no es un número entero.

## 21. La gravedad como curvatura de la forma del universo (Dan, punto 31)

- Verificado (Clifford 1876): las porciones pequeñas del espacio son como "little hills on a surface which is on the average flat", y "Variation of the curvature of space is what really happens" en lo que llamamos movimiento de la materia. https://ncatlab.org/nlab/show/On+the+Space-Theory+of+Matter
- Einstein (1915): la gravedad es curvatura del espacio-tiempo (aceptado).
- Verificado: Wheeler, "Spacetime tells matter how to move; matter tells spacetime how to curve", en *Geons, Black Holes, and Quantum Foam* (con K. Ford), p. 235. https://en.wikiquote.org/wiki/John_Archibald_Wheeler (Wikiquote da el año 2000; no lo comparé con otra edición).
- Verificado: Misner y Wheeler, "Classical physics as geometry" (1957), buscaban "mass without mass" y "charge without charge"; Wheeler mismo "quickly dashed some of the early hopes", y los fermiones "proved difficult to handle". https://en.wikipedia.org/wiki/Geometrodynamics
- Verificado: en teoría gauge, la intensidad del campo es la curvatura de una conexión; el electromagnetismo es el caso U(1), F = dA. https://en.wikipedia.org/wiki/Gauge_theory
- **Lectura.**
  - Aceptado: la gravedad es curvatura del espacio-tiempo; el electromagnetismo es curvatura de un haz de círculos internos; Kaluza–Klein hace a ambos curvatura de una sola forma en 5D.
  - Abierto: por qué el círculo extra es tan pequeño, las partículas predichas que no aparecen, la gravedad cuántica y los fermiones.
  - Tu hipótesis repite a Clifford, Einstein y Wheeler ("curvatura de la forma") y a Kaluza–Klein ("como el campo magnético"). Lo nuevo tendría que ser concreto: por ejemplo, gravedad y electromagnetismo como dos lecturas de una misma forma de Hopf vista desde dimensiones distintas, con algo medible que la teoría actual no prediga.

## 22. ∞ − ∞ con dirección, con un ejemplo (Dan, punto 24)

Supón que solo sabes la dirección de dos cantidades, no su tamaño: "algo positivo" y "algo negativo". ¿Cuánto da la suma?
- 5 + (−3) = 2: positivo.
- 3 + (−3) = 0: cero.
- 3 + (−5) = −2: negativo.

Sin conocer los tamaños, la respuesta honesta es "positivo, cero o negativo": el conjunto {x, 0, −x}. Eso es lo que escribe el hipercuerpo de signos: x + (−x) = {0, x, −x}.

Con infinitos pasa igual. Si n crece sin límite:
- (n + 5) − n = 5,
- n − n = 0,
- n − n² → −∞.

Las tres son "∞ − ∞", y dan resultados distintos. Si guardas solo la dirección, sabes que el resultado está en {0, x, −x}. Si además guardas el tamaño (como en los hiperreales), el resultado queda fijo.

- **Para el MGT (lectura).** La dirección sola reduce lo indeterminado a tres opciones; el tamaño lo resuelve. Esto conecta con la sección 17: la magnitud es lo que convierte "sí o no" en un valor.

## 23. Las dos esferas que Riemann junta (Dan, punto 11.2)

- **Lectura, a confirmar con tu definición.** La esfera de Riemann es lo que queda al proyectar la hiperesfera con Hopf: cada círculo de fase se junta en un punto. Si guardamos dos esferas en lugar de una, sus atributos se corresponden así:
  - Persiste: la posición en la esfera (la dirección) y el enlace de los círculos (π₃, invariante de Hopf, sección 16).
  - Se pierde: la fase global, que solo aparece al comparar dos estados (sección 13).
  - Dónde se juntan: en la proyección misma. Cada punto de abajo es un círculo entero de arriba.
- Penrose da la primera correspondencia ya establecida con esta forma: la esfera de direcciones del cielo es la esfera de estados de espín ½ (sección 13). Esa es la candidata a "primera isología importante".

## 24. ¿Encontré lo que buscaba? (Dan, punto 25)

| Lo buscado | Resultado | Dónde busqué |
| --- | --- | --- |
| Definición de fase (global, relativa, geométrica) | Encontrado | Feynman III, Nielsen y Chuang, Wikipedia |
| Penrose 1959 | Cita y DOI verificados; texto original no abierto | Scilit, Cambridge Core, Baez |
| Geroch 1968 | Encontrado y citado | nLab |
| Nombre de q y −q | Varios nombres técnicos; ninguno equivalente a "polaridad" | Wikipedia, arXiv, MTW |
| Teoría única de lo que persiste entre dimensiones | No existe; está repartida | nLab, Wikipedia |
| Lawvere 1973 | Encontrado y citado | TAC |
| Hjelmslev 1954 original | No abierto; citado vía Taverniers | CORE, búsqueda general |
| Garfield, MMK 4 | No abierto; usé Batchelor | búsqueda general |
| Goethe 1817 | No abierto (sitio bloqueado) | Goethe-Lexicon, Milán |
| Moffatt 1969 | Muro de pago; citado vía fuente secundaria | JFM |
| Klein, Z. Phys. 37 | No abierto; usé su carta en *Nature* | SciSpace |
| Geodinamo descrito como Hopf | No existe publicado | ADS, arXiv, búsqueda general |
| Escaneos de Hopf 1931 y Berry 1984 | Siguen bloqueados por la red de este entorno (sección 12) | Edimburgo, página de Berry |

# Cuarta pasada (17 dic, respuesta de Dan)

Marcas: **Verificado** (abrí la fuente y cito), **Lectura** (mi interpretación), **No encontrado** (digo dónde busqué). Cada sección repite la pregunta y da contexto.

## 25. Qué persiste y qué se pierde al cambiar de dimensión, a fondo (Dan, punto 8.2)

**La pregunta.** Cuando una forma pasa a menos dimensiones (de la hiperesfera a 3D, por ejemplo), ¿qué se conserva y qué se pierde, en cada campo que lo estudia? ¿Alguien lo unificó? ¿Qué significa para el MGT y qué haríamos?

**Contexto.** En la tercera pasada (sección 16) vimos que el tema existe repartido en varios campos. Aquí va campo por campo, con lo que cada uno sabe medir o recuperar.

**a. Categorías: el olvido y la mejor recuperación.**
- Verificado: un funtor "forgets only properties" si es pleno y fiel, "forgets at most structure" si es fiel, y "forgets at most stuff" siempre. https://ncatlab.org/nlab/show/stuff%2C+structure%2C+property
- Verificado: el adjunto es "the most efficient solution to some problem via a method that is formulaic"; en el grupo libre, la unidad es la "inclusion of generators". https://en.wikipedia.org/wiki/Adjoint_functors ; el funtor libre es "a left adjoint to a forgetful functor". https://ncatlab.org/nlab/show/free+functor
- Verificado: la vuelta no pierde nada exactamente cuando "The counit … is a natural isomorphism". https://ncatlab.org/nlab/show/reflective+subcategory
- Ejemplo: de un juego (fichas más reglas) te quedas solo con las fichas. Lo libre rearma un juego con esas fichas y sin reglas. Al compararlo con el original, la diferencia son justo las reglas olvidadas. El adjunto no devuelve lo perdido, pero mide qué se perdió.

**b. Topología.**
- Verificado (Borsuk–Ulam): toda función continua de la n-esfera a ℝⁿ "must map some pair of antipodal points to the same point". Ejemplo de la fuente: en la Tierra siempre hay dos puntos opuestos con la misma temperatura y presión. https://en.wikipedia.org/wiki/Borsuk%E2%80%93Ulam_theorem
- Lectura, muy pertinente: con n = 3, cualquier lectura continua de la hiperesfera con 3 números confunde al menos un par q y −q. Ejemplo: quedarte con (x, y, z) del cuaternión manda 1 y −1 al mismo punto (0, 0, 0). La pérdida que encontramos no es un defecto nuestro: es forzosa. Para no perder hace falta el cuarto número.
- Verificado: la cubierta SU(2) → SO(3) es 2 a 1, con núcleo "q = ±1". https://www.math.brown.edu/~res/M153/spin.pdf
- Lectura: no hay forma continua de elegir el signo para toda rotación. El bit perdido solo se recupera con el camino: por dónde llegaste.
- Verificado: "χ(E) = χ(B)χ(F) for a Serre fibration", y "coverings multiply χ by d". https://s-ye.github.io/tex/berkeley/reading_notes/sss.pdf. La característica de Euler cambia de forma predecible: es un contador de pérdida ya hecho.

**c. Física.**
- Verificado ('t Hooft 1993): en la escala de Planck los grados de libertad son como "Boolean variables defined on a two-dimensional lattice". https://arxiv.org/abs/gr-qc/9310026 ; Susskind 1995, "The World as a Hologram". https://arxiv.org/abs/hep-th/9409089
- Verificado (Bousso 2002): "the area of any surface limits the information content of adjacent spacetime regions", y su origen "has yet to be explained". https://arxiv.org/abs/hep-th/0203101
- Lectura: la holografía es el contraejemplo a "bajar de dimensión siempre pierde". La frontera guarda todo porque la gravedad limita cuánto cabe dentro. Es conjetura con evidencia, no teorema.

**d. Reconstrucción.**
- Verificado (Radon 1917): el problema es "the recovery of a function f from the values of its integrals calculated over all hyperplanes". https://encyclopediaofmath.org/wiki/Radon_transform
- Verificado (teorema de la rebanada): cada proyección es una rebanada de la transformada de Fourier; con muchos ángulos "these slices can be interpolated to build up a complete Fourier transform". https://en.wikipedia.org/wiki/Fourier_slice_theorem
- Verificado (Takens 1981, Teorema 1): para una variedad compacta de dimensión m, con 2m + 1 valores seguidos de una medición "it is a generic property that the map" … "is an embedding". La frase "almost always a diffeomorphism" (con m > 2d) es de la tesis de J. Garland (2018), arXiv 1805.07360, no de Takens. https://en.wikipedia.org/wiki/Takens%27s_theorem ; https://arxiv.org/pdf/1805.07360
- Ejemplo: con la temperatura de un solo termómetro a lo largo del tiempo se reconstruye la forma de todo el sistema del clima. El tiempo pone las dimensiones que faltan.
- No encontrado: una cita directa de que un número finito de proyecciones no basta (Smith, Solmon y Wagner 1977 solo mostraba el resumen).

**e. Información.**
- Verificado (desigualdad de procesamiento): "If X → Y → Z, then … I(X;Y) ≥ I(X;Z)"; "No clever manipulation of the data can improve inference". Un estadístico suficiente "contains all information in X about θ". https://www2.isye.gatech.edu/%7Eyxie77/ece587/Lecture4.pdf
- Ejemplo: para saber si una moneda está cargada basta contar las caras; puedes olvidar el orden sin perder nada. Pero "nada" es respecto a la pregunta: si te importara el orden, sí perdiste.
- Verificado (Shannon 1949): una señal de banda limitada "is completely determined by giving its ordinates at a series of points spaced 1/2W seconds apart". https://web.cs.miami.edu/home/burt/learning/Csc524.092/docs/shannonpaper.pdf
- Verificado (Candès, Romberg y Tao): una señal escasa "can be reconstructed exactly" desde pocas mediciones. https://arxiv.org/abs/math/0409186 ; Donoho 2006. https://people.ece.ubc.ca/janm/Papers_RG/Donoho_IT_April06.pdf

**f. Datos.**
- Verificado (PCA, Bishop): se maximiza la varianza proyectada, y la pérdida es la "sum of the eigenvalues" de las direcciones descartadas. https://ucilnica.fri.uni-lj.si/pluginfile.php/892/course/section/510/bishop-pca.pdf. Es el caso ideal: dice con un número cuánto perdiste.
- Verificado (Whitney): toda variedad de dimensión n "admits an embedding … into the Euclidean space of dimension 2n". https://ncatlab.org/nlab/show/Whitney%20embedding%20theorem. Lectura: Whitney (2n, en 1944) y Takens (2n + 1) dan casi la misma regla: unas 2n coordenadas bastan para no perder nada.

**¿Alguien lo unificó?**
- Verificado (Baez, Fritz y Leinster 2011): la entropía de Shannon es la única medida de pérdida de información que es funtorial, convexo-lineal y continua. https://arxiv.org/abs/1106.1791. Ejemplo (mío, no del artículo): de un dado a "par o impar" pierdes log 6 − log 2 = log 3, y las pérdidas de dos pasos seguidos se suman.
- Verificado (Baez y Fritz 2014): cada medición lleva un "stochastic right inverse" que "provides a hypothesis": una pérdida emparejada con su camino de vuelta. https://www.maths.tcd.ie/EMIS/journals/TAC/volumes/29/16/29-16abs.html
- Verificado (lentes): *get* "generates a view" y *put* "reflects an update on the view with assist of the original source". https://ar5iv.arxiv.org/html/1910.10421 ; la base "could be computed from the view and its complement" (Bancilhon y Spyratos). https://cs.uwaterloo.ca/~david/cs848/background/constant-complement.pdf
- Verificado (interpretación abstracta, Cousot y Cousot 1977): la abstracción y la concreción forman una conexión de Galois, "α(x) ≤ y ⇔ x ≤ γ(y)". La fórmula es de las notas de B. Blanchet (2002), no de la ficha de Cousot. https://cs.nyu.edu/~pmc309/COUSOTpapers/POPL77.shtml ; https://www.cs.tau.ac.il/~msagiv/courses/asv/absint-1.pdf ; https://ncatlab.org/nlab/show/Galois+connection
- Lectura: lo más cercano a una teoría general es la **adjunción** (Galois, libre y olvido, lentes con complemento, inversión bayesiana son casos de ella), y Baez, Fritz y Leinster le ponen número. No encontrado: un teorema único para cualquier transformación (nLab, arXiv, notas de curso).

**Qué significa para el MGT y qué haríamos (lectura).** Para cada transformación del MGT, anotar cinco cosas:
1. Qué se olvida: materia, estructura o propiedad. Ejemplo: hiperesfera → rotaciones 3D olvida estructura (un signo).
2. Si hay recuperación y de qué tipo: adjunto, sección, complemento o Galois; exacta o solo la mejor posible.
3. Cuántas vistas hacen falta: muchas (Radon), unas 2n (Whitney, Takens), al doble de la frecuencia (Shannon) o pocas si es escasa.
4. Cuánto se pierde: entropía, valores descartados o cambio en χ.
5. Respecto a qué pregunta: la pérdida siempre es relativa a lo que importa.

## 26. ¿Qué tan útil sería una regla general? (Dan, punto 8.4)

**La pregunta.** Si el MGT tuviera una regla de qué se conserva y qué se recupera entre dimensiones, ¿para qué serviría y dónde podría fallar?

**Contexto.** Sección 25: no existe un teorema único, pero sí piezas que miden y recuperan.

**Problemas que permitiría plantear o resolver (lectura).**
- **Predecir una pérdida antes de buscarla.** Borsuk–Ulam avisa que toda lectura 3D continua de la hiperesfera confunde algún q con −q. Nos lo habría dicho antes de dibujar.
- **Saber cuándo un resumen es seguro.** Es seguro si es suficiente para la pregunta. Ejemplo: contar caras basta para la moneda.
- **Deshacer una lectura 3D de algo 4D** con varias lecturas (Radon) o con su historia en el tiempo (Takens). En la hiperesfera: seguir el camino continuo de la rotación recupera el signo.
- **Elegir la recuperación sin inventar parches.** El adjunto está fijado por la definición; eso cumple la regla de "sin maromas".
- **Comparar sistemas.** Si dos sistemas pierden lo mismo al bajar de dimensión, es una isología candidata entre ellos.

**Dónde puede fallar.**
- No hay teorema general: la regla sería un procedimiento de registro, no una ley.
- La pérdida depende de la pregunta.
- Las garantías piden condiciones (que sea genérico, de banda limitada, escaso o lineal).
- En dimensión infinita los resultados cambian.
- La holografía sigue siendo conjetura.

**Qué tan útil (lectura).** Alto como herramienta de trabajo: convierte "aquí se pierde algo" en cinco preguntas con respuesta. Bajo como ley: no predice por sí sola en un sistema nuevo. La prueba de utilidad sería que, en un problema histórico, la regla anticipe una pérdida que el resolutor sin el MGT no ve.

## 27. Maneras de representar magnitudes y cómo pasar de una a otra (Dan, punto 15)

**La pregunta.** Boole es binario; Łukasiewicz y la probabilidad usan [0, 1]; Lawvere usa [0, ∞]. ¿Hay varias maneras de representar magnitudes? ¿Cómo se pasa de una a otra?

**Contexto.** Dan vio que entre 0 y 1 hay infinitos valores, y entre 0 e ∞ también. La pregunta es si eso ya está publicado como correspondencia.

**El puente −log.**
- Verificado: la sorpresa de un suceso es su "negative log probability"; un suceso seguro es "perfectly unsurprising" y uno imposible "would be infinitely surprising"; la información de dos sucesos independientes es la suma. https://en.wikipedia.org/wiki/Information_content
- Ejemplo: dos monedas salen cara. Probabilidad ½ × ½ = ¼; sorpresa 1 bit + 1 bit = 2 bits. Multiplicar se vuelve sumar.
- Verificado: el semianillo tropical (mínimo y suma) es "the limit … of the log semiring". https://en.wikipedia.org/wiki/Tropical_semiring ; Litvinov lo llama "Maslov dequantization". https://arxiv.org/abs/math/0507014

**Sí está publicado.**
- Verificado (Bradley, Terilla y Vlassopoulos 2021, §5): "The function − ln: [0, 1] → [0,∞] defines an isomorphism of commutative monoidal preorders"; y "One can get from L to M by applying the negative logarithm to each hom object", citando a Lawvere. https://arxiv.org/pdf/2106.07890
- Verificado (n-Category Café 2014): el orden de [0, 1] "is isomorphic to the poset we use for metric spaces ([0,∞],≥)". https://golem.ph.utexas.edu/category/2014/03/fuzzy_logic_and_enriching_over.html
- Verificado (Leinster): usa literalmente la palabra "magnitude", "a real-valued invariant of metric spaces", que "can be thought of as the 'effective number of points'"; un segmento de largo t tiene magnitud "1+t/2". https://arxiv.org/abs/1012.5857
- Ejemplo: dos puntos casi pegados cuentan como 1; muy lejos, como 2.

**Familias y puentes.**

| Familia | Ejemplo | Puente | ¿Pierde? |
| --- | --- | --- | --- |
| {0, 1} (Boole) | Prendido o apagado | Entra en [0, 1]; de vuelta, con un umbral | El umbral sí: 0,51 y 0,99 quedan igual |
| [0, 1] (probabilidad, difusa) | 70 % de lluvia | −log → [0, ∞] (1 → 0, 0 → ∞) | No: se invierte con e^{−x} |
| Momios p/(1 − p) | 3 a 1 es 75 % | [0, 1) → [0, ∞) con 0 → 0, 1 → ∞ | No |
| Logit | Puntaje de un modelo | (0, 1) → (−∞, ∞) | No |
| [0, ∞] (Lawvere) | Costo de llegar | e^{−x} → [0, 1] | No |
| Círculo (fase) | La hora: 25 h es la 1 | Ángulo módulo una vuelta | Sí: olvida las vueltas |
| Complejos r·e^{iθ} | Una onda | \|z\| se queda con r | Sí: pierde la fase |
| Cuaterniones | Rotación con escala | Norma × punto de la hiperesfera | La norma pierde la dirección |
| Recta proyectiva | Un solo ∞ | Une +∞ y −∞ | Sí: olvida el signo del ∞ |
| Ordinales y cardinales | ω + 1 ≠ 1 + ω | "En qué lugar" frente a "cuántos" | — |
| Hiperreales y surreales | ε infinitesimal | La parte estándar redondea | Sí: pierde ε |
| p-ádicos | 1000 es "pequeño" en base 10 | Tamaño por divisibilidad | — |
| Escalas logarítmicas | +10 dB = 10 veces | log₁₀ | No |

Fuentes: https://en.wikipedia.org/wiki/Odds · https://en.wikipedia.org/wiki/Logit · https://en.wikipedia.org/wiki/Versor · https://en.wikipedia.org/wiki/Projectively_extended_real_line · https://en.wikipedia.org/wiki/Ordinal_arithmetic · https://en.wikipedia.org/wiki/Hyperreal_number · https://en.wikipedia.org/wiki/Surreal_number · https://en.wikipedia.org/wiki/P-adic_number · https://en.wikipedia.org/wiki/Decibel (pH y Richter por analogía, no verificados aparte).

**Lectura.**
- Hay puentes sin pérdida (−log, momios, logit): la misma información en otra forma.
- Hay puentes con pérdida (umbral, módulo, norma, parte estándar, módulo de una vuelta).
- **|z| olvida la fase igual que Hopf olvida un círculo.** Verificado: en Hopf, "any two points on the 3-sphere that differ by a common complex factor map to the same point on the 2-sphere". https://en.wikipedia.org/wiki/Hopf_fibration. Es la misma pérdida un piso más arriba.
- −log y los momios van en sentidos opuestos: con −log lo seguro va a 0; con momios, a ∞. El "arriba" de 0 e ∞ depende del puente elegido, lo que coincide con que la dirección de 0 e ∞ es convención.

## 28. Sierpinski y Mandelbrot (Dan, nota final)

**La pregunta.** ¿Tienen que ver el triángulo de Sierpinski y el conjunto de Mandelbrot con lo que hacemos?

**Contexto.** En el MGT hay 0 e ∞ con dirección, giros (fase), magnitud binaria y MGT anidados.

**Sierpinski.**
- Verificado: Sierpiński lo describió en 1915; se parte en "3 scaled copies of itself", cada una a escala ½. https://en.wikipedia.org/wiki/Sierpi%C5%84ski_triangle
- Verificado: su dimensión es ln 3 / ln 2 ≈ 1,585. https://mathworld.wolfram.com/SierpinskiSieve.html
- Ejemplo: al duplicar el tamaño, una línea cabe 2 veces y un cuadrado 4; el Sierpinski cabe 3. Por eso su dimensión queda entre 1 y 2.
- Verificado: "The Sierpinski sieve is given by Pascal's triangle (mod 2)"; el teorema de Lucas dice cuándo un número de Pascal es impar. https://en.wikipedia.org/wiki/Lucas%27s_theorem. Ejemplo: la fila 4 es 1 4 6 4 1, y solo los bordes son impares.
- Verificado (regla 90): cada celda es el "XOR" de sus vecinas y da "a discrete version of the Sierpiński triangle". https://en.wikipedia.org/wiki/Rule_90
- Verificado (juego del caos): avanzar a la mitad hacia un vértice al azar "will result in the Sierpinski triangle". https://en.wikipedia.org/wiki/Chaos_game

**Mandelbrot.**
- Verificado: son los c para los que repetir z → z² + c desde 0 "remains bounded". https://en.wikipedia.org/wiki/Mandelbrot_set. Artículo de 1980 (trata z → λz(1 − z), la misma familia por cambio de variable): https://people.ucsc.edu/~rmont/classes/chao/2013/Orig_Papers/Mandelbrot.pdf
- Verificado: es de una sola pieza (Douady y Hubbard 1982). https://www.math.brown.edu/jk17/mconn.pdf (es la prueba de J. Kahn, 2001, no el artículo de 1982); su borde tiene dimensión 2 (Shishikura 1998). https://annals.math.princeton.edu/articles/12909
- Verificado: en z → z², el conjunto de Julia "is the unit circle and on this the iteration is given by doubling of angles"; "∞ is a super-attracting fixed point" en la esfera de Riemann. https://en.wikipedia.org/wiki/Julia_set
- Ejemplo: elevar al cuadrado un punto a 30° y distancia 2 lo lleva a 60° y distancia 4. Es girar y escalar a la vez.

**Cuaterniones y 4D.**
- Verificado: los conjuntos de Julia existen "in the 4-D space of the quaternions" (Hart, Sandin y Kauffman 1989, citando a Norton 1982; Crossref da el título "Generation and display of geometric fractals in 3-D", de Alan Norton). https://www.evl.uic.edu/hypercomplex/html/book/rtqjs.pdf ; https://history.siggraph.org/?p=119380
- Verificado: el Mandelbrot de cuaterniones "is a product of the usual Mandelbrot set with a 2-sphere" (Knill 2023). Lectura: no aporta nada nuevo. Knill define el "Hopfbrot" con la parametrización de Hopf, nombre de Paul Nylander. https://arxiv.org/abs/2305.17848
- Verificado: el Mandelbulb (White y Nylander 2009) usa coordenadas esféricas, no cuaterniones. https://en.wikipedia.org/wiki/Mandelbulb
- No encontrado: otra literatura que una fractales con Hopf o con la hiperesfera, aparte de Knill.

**Qué significaría para el MGT (lectura).**
- **Sierpinski:** una regla binaria (par o impar) repetida produce una forma de dimensión intermedia. Corresponde con la magnitud binaria y con la paridad de vueltas. Riesgo: la dimensión fraccionaria mide rugosidad, no un lugar físico entre dimensiones.
- **Mandelbrot:** en z → z², 0 e ∞ atraen y el círculo que los separa es pura fase, donde la fase se duplica. Es casi literal "0 e ∞ con dirección, y la dirección vive en la frontera". Riesgo: pasarlo a cuaterniones no añade nada; lo genuinamente 4D sería algo como el Hopfbrot.
- **Anidamiento:** Sierpinski es anidamiento exacto; Mandelbrot, aproximado, con la constante universal de Feigenbaum (δ ≈ 4,6692, verificado en https://en.wikipedia.org/wiki/Feigenbaum_constants). Sugiere distinguir en el MGT anidamiento exacto y casi igual.
- Para que no sea maroma, cada una de estas correspondencias tendría que dar algo medible: una razón o una dimensión.

# Quinta pasada (17 dic, respuesta de Dan)

Nota de vocabulario. Desde aquí digo **dirección** donde la física dice **fase**. Correspondencia: fase (física, el ángulo sobre la fibra S¹ de Hopf, o el número complejo de módulo 1 que multiplica un estado) = dirección (MGT). Las secciones 1 a 28 usan "fase" en ese mismo sentido; se leen igual con esta correspondencia. El Sandbox también rotula su control como "Fase"; no lo cambié.

## 29. ¿Es nueva y sigue abierta la idea de que el campo de la Tierra, visto en 4D, tenga estructura de Hopf? (Dan, punto 23)

Contexto. En la segunda pasada dije que nadie lo había publicado. Dan pidió revisarlo a fondo antes de emocionarse.

**Respuesta: está publicada en parte. Lo que dice Dan, aplicado al campo real de la Tierra, sigue abierto.** Confianza moderada (~70 %), porque no pude entrar a OpenAlex (403), Semantic Scholar (error) ni a revistas de pago.

29.1 Lo que ya existe (verificado salvo donde digo):
- Kamchatnov 1982 (Sov. Phys. JETP 55:69) usa el mapa de Hopf para construir un equilibrio de MHD donde cada línea de campo está enlazada con todas las demás. Cita: "We use the Hopf mapping to construct a magnetic configuration consisting of closed field lines, each of which is linked with all the other ones". No habla de planetas. https://jetp.ras.ru/cgi-bin/dn/e_055_01_0069.pdf
- Smiet y otros 2015 (PRL 115, 095001): en simulación, un plasma con helicidad se reorganiza solo en toros anidados parecidos a Hopf. Sin Tierra ni dínamo. https://arxiv.org/pdf/1507.08780
- Smiet, Candelaresi y Bouwmeester 2017: esa forma no se sostiene sola; necesita presión externa ("a Taylor state is unattainable"). https://arxiv.org/abs/1610.04719
- Thompson y otros 2014 (PRE 89, 043104): familia de campos tipo Hopf; mencionan que la proporción toroidal/poloidal importa en las estrellas, sin modelarlas. https://arxiv.org/pdf/1310.4229
- Helicidad = enlace de líneas (Moffatt 1969) = invariante de Hopf asintótico (Arnold 1974). Verificado en fuentes que los citan, no en los originales: Xiao, Prior y Yeates 2025 (https://eprints.gla.ac.uk/348971/2/348971.pdf) y Akhmetiev y Dvornikov 2023 (https://arxiv.org/pdf/2303.09254).
- Helicidad del geodínamo: Shebalin 2021 la estima con un modelo ("without magnetic helicity there is no dipole field"), sin hablar de enlace ni de Hopf. https://www.mdpi.com/2311-5521/6/3/99
- Dipolo de Kaluza–Klein = par monopolo–antimonopolo (Farahani y Riazi): https://arxiv.org/pdf/1907.12278 . No es el dipolo terrestre.
- Monopolo de Dirac = haz de Hopf: Ryder 1980, J. Phys. A 13:437, "Dirac monopoles and the Hopf map S³ to S²". Solo vi el título en un índice (lectura). Rañada 1989 (nudos electromagnéticos con el mapa de Hopf): solo el registro en INSPIRE (lectura).
- Lo más parecido a la idea de Dan: un post de Medium de Manuel Alfaro (19 mar 2026), "Earth's Electromagnetic Field Is Projected Geometry", que dice que el campo terrestre es la proyección de un campo en S³ por Hopf. No trae cuentas ni datos. https://medium.com/@m.alfaro.007/open-sourcing-the-universes-code-earth-s-electromagnetic-field-is-projected-geometry-3e80d7642ee5 . Lectura: no quita la novedad científica, pero si publicamos hay que citarlo y separarse con matemáticas y una prueba.

29.2 Lo que no encontré: el campo de la Tierra, de un planeta o de una estrella como fibración de Hopf o con invariante de Hopf distinto de cero; el dipolo 3D como sombra de una geometría 4D de Hopf (salvo Kaluza–Klein y el blog); inversiones del campo o el ciclo solar ligados a la vuelta doble de 720°. Consultas exactas en las notas de trabajo.

29.3 Obstáculos (física estándar, lectura):
1. Un dipolo puro tiene helicidad cero: sus líneas están en planos y no se enlazan. El enlace aparece solo con el campo toroidal, que está escondido dentro del núcleo.
2. Desde la superficie no se ve el campo toroidal; hay que inferirlo con un modelo.
3. El invariante de Hopf es entero; la helicidad es un número real y se disipa. "Hopf" valdría solo en promedio o como aproximación.
4. El núcleo no es S³; habría que decir qué espacio de 4D se proyecta (ℝ³ con un punto al infinito, o un haz tipo Kaluza–Klein).

29.4 Pista sugerente, no probada: el ciclo de Hale. La polaridad del Sol vuelve a ser la misma tras dos inversiones (unos 22 años), como un espinor que vuelve tras 720°. Nadie lo ha publicado así y el parecido no prueba nada.

29.5 Cómo probarlo:
1. Calcular helicidad y número de enlace de las líneas en simulaciones abiertas del geodínamo (MagIC, XSHELLS), por hemisferio y en el tiempo.
2. Buscar toros anidados como los de Smiet 2015 y compararlos con la familia de Thompson 2014.
3. Ver si en una inversión simulada el enlace cambia de signo o pasa por cero (prueba del 720°).
4. Prueba matemática: ver si el dipolo sale como monopolo de Hopf + antimonopolo bajo una proyección explícita (sección 31 la prepara).

29.6 Qué significa para el MGT (lectura): es un caso concreto de pérdida de información de 4D a 3D. Al proyectar se pierde la dirección sobre la fibra; en el núcleo, lo perdido sería el campo toroidal, y la vuelta sería medir o inferir la helicidad. Correspondencias: fase = dirección; enlace o helicidad ≈ cómo se enlazan las fibras que dibujamos. Si la prueba sale, sería la primera correspondencia entre dimensiones del MGT con datos de un sistema real; si falla, marca hasta dónde llega.

## 30. ¿La metodología de recuperación de la cuarta pasada ya existe unificada, o es nueva? (Dan, punto 37)

Contexto. En la sección 25 propuse anotar cinco cosas para cada transformación: (1) qué se olvida, (2) si hay vuelta y de qué tipo, (3) cuántas vistas hacen falta, (4) cuánto se pierde y (5) respecto a qué pregunta. Dan preguntó si eso es mío o ya existe.

**Respuesta: cada par de puntos ya tiene dueño; no encontré nadie que junte los cinco.** Confianza ~70 %, por las mismas bases cerradas. Lo honesto: hoy es una **lista de verificación bien armada**, no un resultado. Un revisor la vería como síntesis evidente.

| Quién | Une |
|---|---|
| Lentes y ópticas (Foster, Pierce y otros 2007; Riley 2018), complemento constante (Bancilhon y Spyratos 1981), conexiones de Galois (Cousot) | 1 + 2 |
| Barwise y Seligman 1997, teoría de canales e infomorfismos | 1 + 2, sin medir |
| Observabilidad de Kalman, problemas bien planteados de Hadamard, Maclaren y Nicholson 2019, Das y Suda 2024 (funtores y extensiones de Kan) | 2 + 3 |
| Unser 2000, Blumensath y Davies 2009, Baraniuk y Wakin, Adcock y Hansen | 3 por dentro |
| Baez, Fritz y Leinster 2011; Rischel y Weichwald 2021 (error que se compone) | 1 + 4 |
| Cuello de botella de información (Tishby, Pereira y Bialek 1999), tasa–distorsión, deficiencia de Le Cam, Fritz 2020 (suficiencia en categorías de Markov) | 4 + 5 |

Todas verificadas en la fuente (enlaces en las notas de trabajo). La deficiencia de Le Cam es la candidata más fuerte que no tenía: compara dos modelos y mide cuánto se pierde respecto a todas las preguntas de decisión a la vez. https://en.wikipedia.org/wiki/Le_Cam_distance

Observación (lectura): los puntos 2 y 3 son la misma idea. Un complemento de Bancilhon–Spyratos es una segunda vista que, junto con la primera, lo recupera todo. Tomografía, Nyquist y Whitney responden en mundos distintos "¿cuántas vistas mínimo?".

Qué la volvería un aporte real (hipótesis que se pueden probar):
1. Ligar 1 con 4: olvidar solo propiedades pierde cero; olvidar estructura o materia pierde una cantidad que se puede calcular.
2. Ligar 1 con 3: predecir el número mínimo de vistas a partir de lo que se olvida, y comprobar que reproduce Nyquist (2W), Whitney (2n) y compressed sensing (K·log N).
3. Ligar 2 con 4: que lo que la ida y vuelta no devuelve sea una entropía condicional o una deficiencia de Le Cam.
4. Rehacer 1–4 respecto a una pregunta y que la composición respete las cotas de Rischel–Weichwald.

Si uno de estos sale como teorema, o falla claro en un caso conocido, ahí sí habría algo nuevo.

## 31. Propuesta: reproducir el monopolo de Dirac como fibración de Hopf en el MGT y en el Sandbox (Dan, punto 22)

Contexto. Dan preguntó si podíamos probar nosotros lo del dipolo de Kaluza–Klein. El monopolo de Dirac como Hopf ya está reconciliado en la física (Ryder 1980), así que es buen primer caso: si el MGT lo reproduce, gana una correspondencia; si no, encontramos un hueco. Es solo propuesta; no toqué el artefacto.

31.1 La idea, sin fórmulas. Cada punto de S² (la esfera de símbolos) tiene encima una fibra: un círculo de direcciones en S³. Si caminamos un lazo cerrado sobre S² y "subimos" el camino a S³ sin girar a lo largo de la fibra (lo que se llama levantamiento horizontal), al volver al mismo símbolo llegamos con otra dirección. El corrimiento es la mitad del ángulo sólido que encierra el lazo. Eso es el campo de un monopolo de carga ½ en el centro (en las unidades de Dirac, la carga mínima). Al encerrar toda la esfera (4π) el corrimiento es una vuelta entera y la dirección cierra: eso es la cuantización de la carga de Dirac.

31.2 Lo comprobé numéricamente (verificado, cálculo propio con Python): para lazos de latitud θ, el corrimiento de dirección medido fue exactamente −Ω/2, con Ω = 2π(1 − cos θ). En θ = 0,3 dio −0,14031 contra −0,14031; en el ecuador, −π; casi en el polo opuesto, −2π. Coincide con el resultado clásico de espín ½ (Berry 1984, del que solo leí el resumen; Ryder 1980, solo el título): lectura, no verificado en el original.

31.3 En el MGT. Correspondencia propuesta:
- foco ↔ punto de S³;
- símbolo ↔ su imagen en S² (lo que el Sandbox ya hace con `fib`);
- dirección ↔ posición sobre la fibra;
- transformación "girar sin cambiar de dirección" ↔ levantamiento horizontal;
- lo que se pierde al bajar de 4D a 3D ↔ la dirección; lo que la recupera ↔ la holonomía (el corrimiento acumulado).
Con esto, "= a medias" (mismo símbolo, otra dirección) sería exactamente lo que deja un lazo alrededor de un monopolo. Es una lectura que hay que probar, no un hecho.

31.4 En el Sandbox, una cuarta demostración ("Monopolo"):
1. Dibujar S² y un lazo de latitud θ con un control de 0° a 180°.
2. Dibujar en la vista 4D la fibra del punto de partida y el levantamiento horizontal del lazo (una curva en S³).
3. Marcar el punto de salida y el de llegada sobre la misma fibra, con el arco entre ellos y su ángulo.
4. Mostrar al lado Ω/2 calculado y el ángulo medido; deben coincidir.
5. Botón para carga n: usar el mapa de Hopf de grado n (o S³ cociente por Z_n) y ver que el corrimiento se multiplica por n.
6. Botón "dipolo": un monopolo +1 y uno −1 en dos puntos de S²; un lazo que encierra a los dos da corrimiento cero, uno que encierra a uno solo no. Eso prepararía la prueba 4 de la sección 29.5.

31.5 Prueba sin navegador, en la línea de run.js: verificar 31.2 para lazos que no sean latitudes, verificar el caso n y el dipolo, y que el lazo de 360° sobre la fibra misma dé 720° en cuaterniones (doble cubierta). Criterio de fallo: si alguna correspondencia de 31.3 obliga a cambiar la definición de una operación del MGT para que cuadre, eso es un parche y hay que anotarlo como hueco, no taparlo.
