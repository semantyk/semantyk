# MGT: correspondencias con los sistemas de pensamiento

2026-12-15 · Dan · MGT v0.10

Dan pidió corresponder la aritmética al MGT, luego el álgebra, "y así, hasta que tengamos las correspondencias necesarias para traducir y transformar lo que corresponda, pero también detectar los mismos huecos del diseño mismo de las matemáticas". Y una carpeta por sistema de pensamiento, cada una con sus correspondencias con los otros. Van cinco:

| Sistema | Carpeta | Ramas | Lo central |
| --- | --- | --- | --- |
| Matemático | matematica/ | Aritmética, álgebra, cálculo, álgebra lineal, teoría de conjuntos, geometría | Los huecos aparecen al reformar; lo perdido tiene forma exacta; 0 e ∞ se intercambian por inversión |
| Lógico | logica/ | Clásica, intuicionista, difusa, paraconsistente, tetralema | Demostrar es transformar; la contradicción es el cero de la lógica; ningún sistema se valida a sí mismo |
| *Laws of Form* (Spencer-Brown) | leyes-de-la-forma/ | Aritmética y álgebra primarias, reentrada | La distinción es la forma más primitiva; lo anterior a ella queda sin definir (16 dic) |
| Nāgārjuna (Madhyamaka) | nagarjuna/ | MMK, *Vigrahavyāvartanī* | La vacuidad no es un fondo; negar las cuatro posiciones; sin tesis (16 dic) |
| Semiótica | semiotica/ | Estoicos, Saussure, Peirce | El Signo: referente, significado y significante, la tríada estoica (18 dic) |

De qué depende cada sistema, y una propuesta de por dónde empezar, en dependencias.md (16 dic).

## Patrones que se repiten

1. **Los huecos aparecen al reformar.** Restar, dividir, sacar raíz, resolver, integrar, abducir: el hueco está siempre en el camino de vuelta.
2. **Lo perdido tiene forma.** El núcleo en el álgebra, la constante + C en el cálculo, el camino en un límite, la dimensión que se aplana en una proyección, las entradas que una compuerta reversible carga. Saber cómo se perdió dice qué se puede recuperar y qué hace falta de fuera (IN-02).
3. **Cada forma nueva paga con otra distinción.** Los negativos, los complejos, los cuaterniones, el límite, la pseudoinversa, las lógicas no clásicas. Y a veces la escalera se acaba (Hurwitz, Abel, Gödel).
4. **Cuando la información no basta, decide el fin.** La raíz principal, el método de suma, la solución más pequeña, la lógica que se elige.
5. **Cero e infinito se intercambian por inversión.** x → ∞ si y solo si 1/x → 0; en la esfera de Riemann son dos polos con el mismo rango. La dualidad está en la carta, no en la esfera (Q1, Q7).
6. **El cero borra distinciones.** Multiplicar por cero en la aritmética y la explosión en la lógica borran todas. El determinante cero en el álgebra lineal borra solo las del núcleo; borra todas únicamente la matriz cero (precisado el 16 dic).
7. **Ningún sistema se valida a sí mismo.** Gödel, Tarski y Turing; MGT.md ya lo dice en su Parte 4.
8. **Las transformaciones también son formas.** Grupos, matrices, derivadas, demostraciones (Q8).
9. **Una forma perdida puede volver.** El infinitesimal (1821 → 1961); Ceres, recuperado por Gauss reformando con mínimos cuadrados (Q9).
10. **Una dualidad nace como un par leído de dos maneras.** Positivo y negativo, real e imaginario, en la teoría de conjuntos; coincide con la hipótesis de Dan: "emergen dos formas opuestas interdependientes" (Q1).
11. **El fondo no cabe como forma.** No hay conjunto de todos los conjuntos. Cuando las matemáticas tocan el fondo, lo vuelven forma con reglas; las propuestas de un fondo sin forma vienen de fuera, de Anaximandro, Cusa y Peirce (Q18).
12. **Guardar antes lo que se va a perder.** El origen (unión disjunta), el orden (ordinal), el camino (hiperreales) y las entradas (Toffoli, Bennett) se recuperan solo si se conservan antes de transformar (consideraciones.md, Pérdidas y recuperaciones).

## Tipos de isología (16 dic)

Dan preguntó si hay isologías que = no representa. Sí: cada símbolo liga dos formas y deja fuera algo distinto. Van de la más estricta a la más laxa.

| Símbolo | Qué afirma | Dirección | Nivel | Qué deja fuera |
| --- | --- | --- | --- | --- |
| = | Igualdad: son la misma cosa | Dos | Dentro | Nada |
| := | Definición: le pone nombre | Una | Fuera | No es una isología: crea el nombre |
| ≡ (identidad) | Iguales para todo valor de las variables | Dos | Dentro | Cómo está escrito cada lado |
| ≡ mod n | Mismo resto al dividir entre n | Dos | Dentro | Los múltiplos de n |
| ↔ | Mismo valor de verdad en una valuación | Dos | Dentro | El contenido |
| ≡ o ⇔ (lógica) | Mismo valor de verdad en todas | Dos | Fuera | La escritura |
| ⊨ | Todo modelo de un lado lo es del otro | Una | Fuera | Las pruebas |
| ⊢ | Hay una derivación | Una | Fuera | El significado |
| ≅ | Isomorfismo: misma estructura, con inversa | Dos | Fuera | Qué elementos son: los enteros ≅ los pares |
| Biyección | Mismo número de elementos | Dos | Fuera | Toda la estructura |
| Isomorfismo de orden | Mismo orden | Dos | Fuera | El álgebra |
| Homeomorfismo | Misma forma topológica | Dos | Fuera | Distancias y tamaño |
| ≃ (homotopía) | Se deforman uno en otro | Dos | Fuera | La forma exacta: un disco ≃ un punto |
| Homomorfismo | Respeta las operaciones | Una | Fuera | Junta elementos: lo que cae en el núcleo |
| ∼ | Misma clase de una relación de equivalencia | Dos | Varía | Las diferencias dentro de la clase |
| ∝ | Proporcionales | Dos | Dentro | La constante |
| ≈ | Casi iguales | Dos, y no transitiva | Informal | El error |
| Dualidad | Traducción que se invierte a sí misma: ∧ y ∨, cubo y octaedro | Dos, invirtiendo | Fuera | La orientación |

**Lo que muestra:** = es la única que no deja nada fuera, y por eso casi nunca liga formas distintas. Toda isología útil entre dos formas distintas es más laxa: dice qué se conserva y qué se ignora. En el MGT, cada isología debería declarar las dos cosas (lectura nuestra, ligada a Q12).

**Preguntas de Dan (16 dic).**

- **¿"Misma estructura" es "misma forma"?** En matemáticas, no del todo. ≅ conserva las operaciones y olvida qué elementos son; "misma forma" en sentido estricto es el homeomorfismo, que conserva la forma topológica y olvida distancias. Que ≅ sea "misma forma" en el sentido del MGT es correspondencia nuestra, a probar.
- **El residuo como información.** ≡ mod n olvida el cociente y guarda el resto r de a = qn + r. Ese resto sirve para recuperar: el teorema chino del resto dice que los restos de un número entre varios módulos sin factores comunes lo fijan entre 0 y el producto de los módulos. Viene del *Sunzi Suanjing* (siglos III a V, libro 3, problema 26: un número que da resto 2 entre 3, 3 entre 5 y 2 entre 7, que es 23) y lo hizo general Qin Jiushao en 1247. Es el tercer camino de recuperación: cada isología laxa deja candidatas, y otra isología laxa elige entre ellas (consideraciones.md, "Tres caminos para recuperar").
- **Un ejemplo de ≅, elementos distintos y misma estructura.** Las potencias de *i* al multiplicar (1, *i*, −1, −*i*) ≅ los números 0, 1, 2, 3 al sumar módulo 4: 1 ↔ 0, *i* ↔ 1, −1 ↔ 2, −*i* ↔ 3. Multiplicar por *i* es sumar 1, e *i*⁴ = 1 es 1 + 1 + 1 + 1 ≡ 0. Lo que ≅ deja fuera es qué son los elementos: unos son números complejos y otros restos.

## Huecos del MGT que mostraron los sistemas

| Hueco | Dónde | Pregunta |
| --- | --- | --- |
| H1. Foco en la matemática pura | Aritmética | Q10, en parte: Dan, el foco es la unidad, una forma del fondo |
| H2. La identidad | Aritmética | Q11, con hipótesis: el neutro depende de la transformación |
| H3. El papel del transformador | Todos | Q8, en parte: Dan, en a + b las dos son formas iniciales |
| H4. El igual como condición | Álgebra | En Q12 |
| H5. Para qué formas vale una isología | Álgebra, cálculo, lógica | Q12, en parte respondida por los cuantificadores |
| H6. Existir sin forma escribible | Álgebra, cálculo, lógica | Q13 |
| H7. El camino | Cálculo | Q14 |
| H8. Cadenas infinitas | Cálculo, lógica | En Q14 |
| H9. Cuánto se pierde | Álgebra lineal | Q15 |
| H10. La forma y su carta | Álgebra lineal | En Q7 |
| H11. Qué vale mientras dos formas chocan | Lógica | Q16 |
| H12. Qué hace verdadera una forma | Lógica | Q17 |
| H13. El fondo como lo que no puede ser forma | Teoría de conjuntos | Q18 |
| H14. Dentro de qué se distingue | Teoría de conjuntos | En Q18 |

Los sistemas ya tienen forma exacta para varios de estos huecos: cuantificadores (H5), límites (H7, H8), rango, nulidad y valores singulares (H9), invariantes (H10), lógicas paraconsistentes (H11). Llevar alguna al MGT cambia MGT.md, y eso es decisión de Dan.

Fuentes de los tipos de isología: Wikipedia, "List of mathematical symbols": https://en.wikipedia.org/wiki/List_of_mathematical_symbols · "List of logic symbols": https://en.wikipedia.org/wiki/List_of_logic_symbols · "Isomorphism": https://en.wikipedia.org/wiki/Isomorphism · "Homotopy": https://en.wikipedia.org/wiki/Homotopy · "Homomorphism": https://en.wikipedia.org/wiki/Homomorphism · "Equivalence relation": https://en.wikipedia.org/wiki/Equivalence_relation · "Duality (mathematics)": https://en.wikipedia.org/wiki/Duality_(mathematics) · "Logical consequence": https://en.wikipedia.org/wiki/Logical_consequence
