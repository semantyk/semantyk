# MGT: correspondencias operador por operador

2026-12-16 · Dan · MGT v0.10

Dan pidió revisar uno por uno los operadores que aún no habíamos conversado. Cada archivo sigue el paso fijo de metodo/protocolo.md: la definición original con su fuente, lo que la definición dice y lo que no, los componentes del MGT, lo que pierde y cómo se recupera, dualidades, huecos y preguntas para Dan. En cada archivo, la columna "Definición" viene de la fuente; todo lo demás es lectura nuestra.

## Índice

| Operador | Archivo | Definición original | Qué pierde | Hueco principal |
| --- | --- | --- | --- | --- |
| ¬ | negacion.md | Aristóteles; Boole 1847, 1 − x; Frege 1879, primitivo; Heyting 1930, signo | Clásica: nada. Intuicionista: de ¬¬A no sale A | Tomar el afuera de una distinción, por nombrar |
| ∧ | conjuncion.md | Estoicos; Boole 1847, xy; Heyting 1930, signo | Si da falso, cuál de tres casos (PR-10) | Borrar una entrada frente a borrar todo, por nombrar |
| ∨ | disyuncion.md | Estoicos: exclusiva; Boole: + solo para clases disjuntas; Jevons 1864: inclusiva | Si da verdadero, cuál de tres casos (PR-10) | Una forma de un terreno que se extiende de dos maneras (H5, Q12) |
| → | condicional.md | Filón de Megara; Frege 1879; Principia 1910, implicación material | Si da verdadero, cuál de tres casos; el vínculo entre A y B | Tres definiciones rivales del mismo signo (H12, Q17); en BHK, transformador hecho forma (Q8) |
| ↔ | bicondicional.md | Frege 1879, identidad de contenido; Principia 1910; signo de Becker 1933 | Un bit de dos; se recupera con una entrada | El igual que se calcula (↔) y el que se afirma (≡) (H4) |
| ⊕ | disyuncion-exclusiva.md | Estoicos; diferencia simétrica antes de Stone, que la hizo la suma del anillo (1936) | Un bit de dos; ⊕ es su propia inversa | Perder con remedio exacto frente a perder sin remedio (Q15) |
| ⊢ | derivabilidad.md | Frege 1879: trazo de juicio, afirma un contenido; Gentzen 1934–1935: secuentes | Cuál derivación fue (el camino) y qué premisas se usaron | El acto de afirmar una forma (H12, Q17) |
| aⁿ | potencia.md | Euclides VII, def. 16–19; Descartes 1637, signo; Euler 1748, exponente variable y a⁰ = 1 | Cuál par fue (2⁴ = 4²); con exponente par, el signo | El exponente pasó de nombre a variable (H3, Q8); 0⁰ |
| ⁿ√a | raiz.md | Euclides, "lados"; al-Juarismi, "raíz"; Rudolff 1525, signo | Lo que la potencia ya perdió: el signo, la fase | Se define como condición; elegir una raíz pide un fin (H4) |
| log | logaritmo.md | Napier 1614, cinemática; Bürgi 1620; Euler 1748, el exponente | La base, si no se guarda; en los complejos, cuál de infinitos valores | Una correspondencia entre dos series que se volvió transformador, por nombrar |
| f′ | derivada.md | Newton, fluxiones (1671); Leibniz 1684; Lagrange 1797; Cauchy 1823, límite | Las constantes (PR-10) | Cuatro definiciones originales; el camino (H7, Q14) |
| ∫ | integral.md | Leibniz 1675 y 1686, *summa*; Cauchy 1823; Riemann 1854; Lebesgue 1902 | Cómo se repartía f, y la constante | La suma infinita (H8); Riemann pide que el camino no importe (H7) |
| ∘ | composicion.md | Euler 1748; Cayley 1854; Dedekind 1888, ψ(φ(s)) | Los factores y el valor intermedio | Dónde va el transformador cuando es forma (H3, Q8) |
| ∪ | union.md | Boole: solo clases disjuntas; Jevons 1864; Peano 1888, signo; Zermelo 1908 | De dónde venía cada elemento (PR-10) | Si unir resignifica o desenfoca (Q6, H2) |
| ∩ | interseccion.md | Boole, xy; Dedekind 1888, sin sentido si no hay comunes; Peano, signo | Lo que solo estaba en uno; A ∩ ∅ = ∅ | Lo compartido: ¿enfocar o desenfocar?, por nombrar |
| ∈ | pertenencia.md | Peano 1889, ε = *est*; Zermelo 1908, primitivo | Todo menos dentro o fuera (PR-11) | El acto de enfocar frente a la relación que deja (H14) |
| ⊆ | inclusion.md | Gergonne 1816–1817; Peirce 1880; Dedekind 1888, Teil; Peano 1889 | Lo que sobra en la clase mayor | Isología de un solo sentido, por nombrar (H5) |
| 𝒫(A) | conjunto-potencia.md | Cantor 1890–1891, funciones en {0, 1}; Zermelo 1908, Axioma IV | Nada: la unión de las partes devuelve A | Existir sin forma escribible (H6, Q13); el fondo (H13) |
| ≤ | orden.md | Euclides V (Eudoxo); Harriot 1631; Peirce 1880; Hausdorff 1914, orden parcial | Si fue < o =; cuánto mayor; si dos formas son incomparables | Isologías con dirección y formas incomparables, por nombrar |
| det | determinante.md | Seki 1683; Leibniz 1693; Cramer 1750; Cauchy 1812 | Cuál matriz era; todo menos un número (PR-11) | Una forma final que responde sobre otra transformación (H9, H10) |
| · | producto-punto.md | Grassmann 1844; Hamilton 1844, parte escalar; Gibbs 1881 | La parte perpendicular (PR-5); cuáles vectores | De dónde sale la medida de una isología inicial, por nombrar |

## Lo que se repite

1. **Cinco operadores no son transformaciones sino relaciones:** ∈, ⊆, ≤, ⊨ y, en su origen, ⊢. No producen una forma: dicen cómo están dos. Cuatro de ellos tienen dirección (a ⊆ b no es b ⊆ a). El MGT tiene isologías, pero no dice si una isología puede tener un solo sentido.
2. **La definición original era más estrecha que la vigente.** La suma de Boole solo valía para clases sin elementos comunes, la disyunción original era exclusiva, la integral de Cauchy solo para funciones continuas. Lo que hoy se pierde a veces no se perdía con la definición original (la unión de Boole no pierde "si estaba en los dos").
3. **Los operadores inversos se definen como condición.** La raíz y el logaritmo dicen qué cumple la respuesta, no cuál es; elegir una (raíz principal, rama principal) es un fin que la definición no trae. Coincide con el patrón 4 de ../resumen.md: cuando la información no basta, decide el fin.
4. **Hay operadores con varias definiciones originales que compiten:** el condicional (Filón, Diodoro, Crisipo), la derivada (Newton, Leibniz, Lagrange, Cauchy), la negación (clásica e intuicionista). Cuál es "la más pura" no lo dice la historia: es decisión de Dan.
5. **Pocos conservan:** la negación clásica, el conjunto potencia y ⊕ con una entrada guardada. Las versiones intuicionistas (BHK) de ∧ y ∨ conservan porque guardan la prueba de cada parte, y el producto de Hamilton conserva lo que Gibbs perdió al partirlo en punto y cruz.

## Huecos nuevos del MGT, por nombrar

- **Isología con dirección:** ⊆, ≤, ⊨ (orden.md, inclusion.md).
- **Formas incomparables** en un mismo foco (orden.md).
- **El acto frente a la relación que deja:** enfocar frente a estar dentro (pertenencia.md), afirmar frente a lo afirmado (derivabilidad.md).
- **Una isología que se vuelve transformador:** el logaritmo de Napier (logaritmo.md).
- **Tomar el afuera de una distinción** (negacion.md).

Llevar alguno al MGT cambia MGT.md, y eso es decisión de Dan.

## Hallazgos sobre archivos anteriores

Al auditar salieron precisiones sobre archivos que no son de esta carpeta. No se editaron aquí; quedan para el hilo que es dueño de esos archivos.

| Archivo | Dice | Precisión |
| --- | --- | --- |
| matematica/conjuntos.md, sección 1 | Pertenecer = enfocar, "encaja" | ∈ es una relación que supone la clase ya formada; el acto que distingue es la separación (Zermelo, Axioma III). Encaja con costo |
| matematica/conjuntos.md y consideraciones.md (PR-2, PR-10) | La unión pierde "si estaba en los dos" | Vale para la unión de Jevons (1864); la de Boole y la de Cantor eran solo para clases disjuntas |
| matematica/conjuntos.md, sección 1 | La función es el conjunto de sus pares | Dedekind (1888) la definió como ley; los pares son posteriores (autor no verificado) |
| matematica/conjuntos.md, sección 3 | Cantor 1892, con funciones de A en {0, 1}, "lo mismo que las partes" | Jahresbericht DMV 1 (1890–1891), con el intervalo [0, 1]; la equivalencia con las partes es posterior |
| ../resumen.md, patrón 6, y consideraciones.md, PR-12 | Determinante cero borra toda distinción | Pierde el núcleo, como dice algebra-lineal.md; solo la matriz cero borra todo |
| matematica/algebra-lineal.md, sección 2 | El volumen, con Seki, Leibniz y Cramer | La lectura de volumen es de Lagrange (1773); la definición original era para eliminar incógnitas |
| logica/sistema.md, sección 10 | A → B corresponde a A ≤ B | A → B vale 1 si y solo si A ≤ B; como operación es 1 − A + AB |
| logica/sistema.md, sección 10 | Frege (1879) define Γ ⊢ φ | El trazo de Frege afirma un solo contenido; no es una relación entre premisas y conclusión |
| logica/sistema.md, secciones 10 y 11 | La suma del anillo es de Stone (1936) | Stone (1938) dice que ya la conocían Schröder, Daniell, Bernstein y Zhegalkin; lo suyo es la equivalencia con las álgebras de Boole |
| logica/sistema.md, sección 10 | Boole (1854) puso x² = x | En 1847 era la ley del índice, xⁿ = x; en 1854 la cambió por x² = x |
| logica/sistema.md, sección 11 | Tres primitivos en la *Begriffsschrift* | También la identidad de contenido (≡); y además de modus ponens, Frege usa la sustitución |
| logica/sistema.md, sección 1 | ∀ y ∃ de Frege (1879) | Frege solo tenía la generalidad; no tenía signo para ∃ |
| matematica/aritmetica.md, sección 2 | aⁿ es multiplicar a n veces; la pérdida con (−3)² | aⁿ tiene n factores; dentro de los naturales, la pérdida es 2⁴ = 4² |
| matematica/calculo.md, sección 1 | ε-δ de Cauchy, 1821 | ε aparece en 1821; la primera demostración ε-δ es de 1823 |
| matematica/calculo.md, sección 5 | Berkeley contra los infinitesimales | Sus "ghosts of departed quantities" son los incrementos de las fluxiones de Newton |
| glosario.md, Agregar | "Unir" como palabra asociada; la forma final es una distinción nueva | A ∪ B no agrega elementos: queda como pregunta en union.md |

## Lo que no se pudo verificar

Cada archivo lo marca como "no verificado" donde aparece. Lo principal: el origen del signo ∘ (quizá Bourbaki, 1944), de ⊕ y de ≤ con una barra; quién escribió primero Γ ⊢ φ como relación; quién fijó la raíz principal; quién definió la función como conjunto de pares; y los textos originales en griego, latín y alemán donde solo se leyó una traducción.
