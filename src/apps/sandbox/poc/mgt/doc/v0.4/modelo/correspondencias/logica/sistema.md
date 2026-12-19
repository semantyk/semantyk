# MGT: correspondencias con el sistema lógico

2026-12-15 · Dan · MGT v0.10

Segundo sistema de pensamiento, después del matemático (../matematica/sistema.md). Mismas marcas: **encaja**, **encaja con costo** o **no encaja**, y cada desencaje se anota como hueco, sin forzarlo.

## 1. Los elementos

| Lógica | MGT | Encaje |
| --- | --- | --- |
| Proposición | Forma | Encaja |
| Conectivas (no, y, o, si… entonces) | Transformaciones de proposiciones | Encaja. Boole (1847, 1854) las escribió como álgebra: y es multiplicar, no es 1 − x |
| Deducción | Cadena de MGT: de premisas (formas iniciales) a conclusión (forma final) | Encaja. Una demostración es un programa y una proposición es un tipo (Curry, 1934; Howard, 1969): demostrar es transformar |
| Abducción (Peirce, 1878–1903) | Reformar: de lo observado a la hipótesis que lo explicaría | Encaja. Es la forma inicial = hipótesis del método científico de Dan |
| Inducción | Abstraer: de casos a una regla | Encaja con costo: Hume (1739) mostró que ningún número de casos la garantiza (Q10) |
| Cuantificadores ∀ (Frege, 1879, la generalidad) y ∃ (Frege no tenía signo; lo expresaba como no todos no; corregido el 16 dic) | Para qué formas vale una isología | Encaja: es la forma que pedía H5 (sección 3) |
| Verdad (Tarski, 1933) | Isología entre una oración y lo que dice | Encaja con costo: el MGT no dice qué hace verdadera una forma (hueco H12) |
| Contradicción (A y no A) | Dos formas que chocan | No encaja: el MGT no dice qué vale mientras chocan (hueco H11) |

## 2. Qué conectivas pierden información

| Conectiva | ¿Conserva información? | Qué pierde | Cómo se recupera |
| --- | --- | --- | --- |
| No | Conserva: de la salida se sabe la entrada | Nada | Negar otra vez |
| Y | Pierde | Si da falso, no dice cuál de las dos lo era | Cargar las entradas con la salida (compuerta de Toffoli) |
| O | Pierde | Si da verdadero, no dice cuál | Igual que y |
| Si… entonces | Pierde | Si da verdadero, quedan tres casos posibles | Guardar las dos entradas. Saber A basta solo si A es verdadero (corregido el 16 dic) |

Perder información en lógica tiene costo físico: borrar un bit disipa al menos kT ln 2 de energía (Landauer, 1961). Y tiene remedio exacto: las compuertas reversibles (Toffoli, 1980; Fredkin y Toffoli, 1982) hacen y, o y no sin perder nada, porque cargan las entradas junto con la salida. Las compuertas cuánticas tienen que ser así. Es la otra cara de IN-02: no solo detectar cómo se pierde, sino diseñar la transformación para que no pierda (IN-04).

## 3. Los cuantificadores responden en parte Q12

Q12 pregunta cómo dice el MGT para qué formas vale una isología. La lógica tiene la forma exacta desde Frege:

- **Para todas:** ∀x. Una identidad, como (a + b)² = a² + 2ab + b².
- **Para algunas:** ∃x. Una ecuación, como 3x + 4 = 19.
- **Para un terreno:** ∀x ∈ T. Una ley que vale en su terreno (HF-8).

Es una respuesta que el MGT podría tomar. Tomarla cambia MGT.md, y eso es decisión de Dan.

## 4. Deducir conserva la verdad; reformar la arriesga

- **La deducción no agrega información.** La conclusión ya estaba en las premisas. Conserva la verdad, pero no deja recuperar las premisas: de la conclusión no se sabe de dónde vino.
- **La abducción reforma.** De "el pasto está mojado" a "llovió". Como deducción es un error (afirmar el consecuente); como método es cómo se descubre. Es la ingeniería inversa de IN-02: elegir, entre las formas iniciales posibles, la que el fin dice que hay que probar.
- **Por eso una hipótesis se prueba.** Reformar devuelve candidatos, no la forma inicial, igual que una solución ajena en el álgebra.

## 5. Lógicas que llenaron huecos

| Hueco | Lógica que lo llenó | Qué pagó |
| --- | --- | --- |
| Verdades intermedias | Lógica trivalente (Łukasiewicz, 1920); lógica difusa (Zadeh, 1965), con grados de verdad entre 0 y 1 | La verdad deja de ser sí o no. "Entre 0 y 1 también está infinito", como dijo Dan |
| Lo infinito no siempre es sí o no | Intuicionismo (Brouwer, 1907–1908): algo existe si se puede construir | El tercero excluido, A o no A. Es exactamente la distinción de Q13: existir contra poder escribirse |
| Una contradicción lo vuelve todo verdadero | Lógica paraconsistente (Jaśkowski, 1948; da Costa, 1963) | Algunas reglas clásicas. A cambio se puede razonar mientras dos formas chocan |
| Ninguna de las cuatro posiciones | Tetralema (catuṣkoṭi): es, no es, ambas, ninguna. Nāgārjuna (c. s. II) niega las cuatro ante lo último | Renunciar a toda forma ante lo último |
| Paradojas de lo que se nombra a sí mismo (Russell, 1901) | Teoría de tipos (Russell, 1903; la versión ramificada, 1908) | Prohibir que una forma se contenga a sí misma |

Dos de estas filas tocan el MGT de cerca:

- **La explosión es el multiplicar por cero de la lógica** (correspondencia nuestra). En la lógica clásica, de A y no A se sigue cualquier cosa. Todas las formas quedan iguales y se pierde toda distinción, como 0 · x = 0. Las lógicas paraconsistentes conservan las distinciones durante el choque. Reconciliar empieza con dos formas que chocan (gravedad y cuántica), así que importa qué vale mientras chocan (Q16).
- **El tetralema niega toda forma, como el fondo del MGT** (correspondencia nuestra, inferida). Las cuatro posiciones son formas, y lo último no cabe en ninguna. Es la correspondencia más cercana que encontré al fondo sin forma y a las no-dualidades de Dan (Q7).

## 6. Lo que ningún sistema hace

- **Gödel (1931).** Todo sistema formal consistente que contenga la aritmética tiene verdades que no puede demostrar, y no puede demostrar su propia consistencia. Verdadero no es lo mismo que demostrable (Q13).
- **Tarski (1933).** Un lenguaje no puede definir su propia verdad.
- **Turing (1936).** Ningún procedimiento general decide si un programa termina. En el MGT: no hay modo general de saber si una cadena llega a su forma final (H8).

Los tres dicen lo que MGT.md ya dice de sí mismo en la Parte 4: no se valida a sí mismo. Es una correspondencia que el MGT ya tenía, ahora con forma exacta.

## 7. Lo que muestran

1. **La lógica es transformación.** Demostrar es transformar; la abducción es reformar; los cuantificadores dicen para qué formas vale una isología.
2. **Las conectivas conservan o pierden, como las operaciones.** No conserva; y, o, si… entonces pierden. Y lo perdido se puede conservar a propósito (compuertas reversibles).
3. **La contradicción clásica borra toda distinción.** Es el cero de la lógica. Hay lógicas que no la dejan borrar.
4. **Cada lógica elige qué distinciones sobreviven.** Clásica, intuicionista, difusa o paraconsistente: la elección la hace el fin.
5. **Ningún sistema se valida a sí mismo.** Gödel, Tarski y Turing lo prueban en sus terrenos.
6. **El tetralema es la forma más cercana al fondo** (inferido): ninguna posición lo contiene.

## 8. Correspondencias con el sistema matemático

La tabla completa está en ../matematica/sistema.md. Lo central: la lógica se escribe como álgebra (Boole), la explosión es el multiplicar por cero, los cuantificadores son los que pide ε-δ, demostrar es transformar (Curry–Howard), y Gödel muestra que la aritmética no se valida a sí misma.

## 9. Huecos

### Del MGT

- **H11. Qué vale mientras dos formas chocan.** El MGT reconcilia, pero no dice cómo razonar antes de reconciliar, con dos formas que se contradicen (Q16).
- **H12. Qué hace verdadera una forma.** El MGT tiene isologías entre formas, pero no dice qué hace verdadera una forma. Si el fondo no tiene forma, una isología con el fondo no se puede escribir: la verdad quedaría entre formas, o en la medición (Q17).
- **H5, en parte respondido.** Los cuantificadores son la forma que faltaba (sección 3).
- **H6, con forma exacta doble.** El intuicionismo (existir es poder construir) y Gödel (verdadero no es demostrable) son dos respuestas a Q13.

### De la lógica (huecos de diseño)

- **G1. Incompletitud:** hay verdades que el sistema no demuestra (Gödel).
- **G2. Indecidibilidad:** hay preguntas que ningún procedimiento responde (Turing).
- **G3. Explosión:** en la lógica clásica una contradicción vuelve todo verdadero.
- **G4. Autorreferencia:** una forma que habla de sí misma puede romper el sistema (el mentiroso, Russell).
- **G5. No hay una sola lógica.** El tercero excluido, la bivalencia y la explosión se aceptan o no según el fin.

## 10. Cada operador en los componentes del MGT (16 dic)

Dan preguntó si cada operador lógico y matemático tiene su correspondencia con los componentes del MGT: foco, fin, formas, transformador, transformación e isologías. **Hasta ahora no lo había hecho así.** Las secciones 1 y 2 corresponden las conectivas solo como transformaciones, con lo que pierden; no daban foco, fin ni isología para cada una, y faltaban ↔, ⊕, ⊢ y ⊨. La aritmética da el foco para la rama (la unidad) y no el fin de cada operación. Esta sección lo completa.

La columna de definición viene de las fuentes. Las de fin, foco y componentes del MGT son correspondencias nuestras: el fin de cada operador es la pregunta que responde, leída por mí.

### El foco y la condición de Boole

En la lógica de dos valores, el **foco** es el valor de verdad de cada proposición: la distinción verdadero o falso, que Boole escribió 1 y 0. Boole puso como ley x² = x en 1854; en 1847 era la ley del índice, xⁿ = x (precisado el 16 dic), y esa ecuación solo tiene dos soluciones, 0 y 1. Por eso la lógica de dos valores es la aritmética restringida a 0 y 1, y muchas conectivas son operaciones aritméticas sobre esos dos números.

### Conectivas

| Operador | Fin (pregunta que responde) | Formas iniciales → final | Transformador (definición) | Correspondencia matemática | Isología que la liga | Qué pierde | Cómo se recupera |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ¬A | ¿No se da A? | A → ¬A | Invierte el valor | 1 − A (Boole) | ¬¬A ≡ A | Nada | Negar otra vez |
| A ∧ B | ¿Se dan las dos? | A, B → A ∧ B | Verdadero solo si las dos lo son | AB (Boole); mín(A, B) | De Morgan: ¬(A ∧ B) ≡ ¬A ∨ ¬B | Si da falso, cuál de los tres casos | Guardar las entradas (Toffoli) |
| A ∨ B | ¿Se da al menos una? | A, B → A ∨ B | Falso solo si las dos lo son | A + B − AB; máx(A, B). El + de Boole valía solo para clases sin elementos comunes; el o inclusivo es de Jevons (1863, publicado en 1864) | ¬(A ∨ B) ≡ ¬A ∧ ¬B | Si da verdadero, cuál de los tres casos | Guardar las entradas |
| A → B | ¿Falla que se dé A sin B? | A, B → A → B | Falso solo si A es verdadero y B falso | 1 − A + AB; vale 1 si y solo si A ≤ B, que es una relación y no una operación (precisado el 16 dic) | A → B ≡ ¬A ∨ B | Si da verdadero, cuál de los tres casos | Guardar las dos entradas |
| A ↔ B | ¿Coinciden? | A, B → A ↔ B | Verdadero si tienen el mismo valor | 1 − (A ⊕ B); A = B | A ↔ B ≡ (A → B) ∧ (B → A) | Cuál de los dos pares | Guardar una entrada: la otra se deduce |
| A ⊕ B | ¿Difieren? | A, B → A ⊕ B | Verdadero si tienen distinto valor | A + B módulo 2: la suma del anillo booleano. Stone (1936) probó que anillos y álgebras de Boole son lo mismo; la suma ya estaba en Schröder, Daniell, Bernstein y Zhegalkin, como él mismo dice (1938) (corregido el 16 dic) | A ⊕ B ≡ ¬(A ↔ B) | Cuál de los dos pares | Guardar una entrada (compuerta CNOT) |

### Cuantificadores

| Operador | Fin | Formas iniciales → final | Transformador | Correspondencia matemática | Isología | Qué pierde | Cómo se recupera |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ∀x φ(x) | ¿Vale para todas? | φ y su dominio → una proposición | Recorrer el dominio | Producto Π (Peirce, 1885); ínfimo | ¬∀x φ ≡ ∃x ¬φ | Si es falso, cuál x falla | Guardar el contraejemplo |
| ∃x φ(x) | ¿Vale para alguna? | φ y su dominio → una proposición | Recorrer el dominio | Suma Σ (Peirce, 1885); supremo | ¬∃x φ ≡ ∀x ¬φ | Cuál x la cumple (el testigo) | Guardar el testigo. Es lo que exige el intuicionismo: probar ∃x φ es dar un a y una prueba de φ(a) (interpretación de Brouwer, Heyting y Kolmogorov) |

Los cuantificadores vienen de la lógica (Frege, 1879; Peirce, 1880 y 1885) y las matemáticas los adoptaron. El signo ∃ lo usó Peano (1897) como E invertida, y Russell fue el primero en usarlo para ligar variables; ∀ es de Gentzen (1935).

### Lo que está fuera del lenguaje: deducir y valer

| Operador | Fin | Componente del MGT | Definición | Correspondencia matemática | Qué pierde | Cómo se recupera |
| --- | --- | --- | --- | --- | --- | --- |
| Γ ⊢ φ | ¿Se puede derivar φ de Γ? | Cadena de transformaciones: las premisas son formas iniciales, las reglas de inferencia el transformador, φ la forma final | φ se obtiene de Γ aplicando reglas. La relación entre premisas y conclusión es posterior a Frege: su trazo de juicio (1879), del que viene el signo ⊢, afirma un solo contenido (corregido el 16 dic) | Composición de funciones: una prueba es un programa (Curry, 1934; Howard, 1969, publicado en 1980) | Cuál derivación fue, y qué premisas se usaron | Guardar la prueba como objeto (el término de prueba) |
| Γ ⊨ φ | ¿Todo modelo de Γ es modelo de φ? | Isología de una sola dirección, no transformación: liga dos formas sin producir una nueva | Todo modelo en que valen las premisas hace verdadera la conclusión (Tarski, 1936) | Inclusión de conjuntos: los modelos de Γ están dentro de los de φ | En cuáles modelos vale | Guardar los modelos |

Hay pares que repiten la misma relación en dos niveles: → dentro del lenguaje y ⊢ fuera; ↔ dentro y ≡ fuera. El de dentro es una transformación que da una proposición; el de fuera es una transformación o una isología sobre proposiciones. En el MGT es la diferencia entre una transformación y lo que se dice de ella.

### Lo que un sistema tiene y el otro no

| Del lado matemático, sin contraparte en la lógica de dos valores | Del lado lógico, sin contraparte en la aritmética |
| --- | --- |
| La magnitud: todo valor distinto de 0 y 1 | La derivación como objeto (⊢) |
| El signo: en el anillo booleano x + x = 0, así que −x = x y positivo y negativo coinciden | Necesidad y posibilidad (□, ◇; Lewis, 1912 y 1918). En topología tienen una contraparte propuesta que no verifiqué |
| El ∞, los límites, la derivada y la integral | |
| i y los complejos | |
| La división: ∧ no tiene inversa | |

Las lógicas con más valores (Łukasiewicz; la difusa de Zadeh, en [0, 1]) recuperan la magnitud a costa de la bivalencia (sección 5).

### Las operaciones matemáticas sin contraparte, en los mismos componentes

El foco es la unidad (Dan, 15 dic; Peano empezó en 1, en 1889).

| Operación | Fin | Formas iniciales → final | Transformador | Isología | Qué pierde | Cómo se recupera |
| --- | --- | --- | --- | --- | --- | --- |
| a ÷ b | ¿Cuántas veces cabe b en a? | a, b → q | La inversa del producto | q · b = a | El par: 6 ÷ 3 = 4 ÷ 2 | Guardar b |
| aⁿ | ¿Qué da a multiplicado por sí mismo n veces? | a, n → aⁿ | Producto repetido | (aⁿ)ᵐ = aⁿᵐ | Con n par, el signo de a | Guardar el signo |
| lím f(x), x → c | ¿A qué valor se acerca f? | f, c → L | La definición ε-δ (Weierstrass) | Para todo ε > 0 hay δ > 0 que deja f(x) a menos de ε de L | Qué función era: muchas tienen el mismo límite | Guardar f |
| f′ | ¿Cuánto cambia en cada punto? | f → f′ | El límite del cociente de diferencias | (f + C)′ = f′ | La constante | Una condición inicial |
| ∫ₐᵇ f | ¿Cuánto se acumula? | f, a, b → un número | El límite de sumas (Riemann) | ∫ₐᵇ f = F(b) − F(a) | La forma de f: muchas tienen la misma integral | Guardar f |

### Lo que muestra

1. **Cada conectiva tiene su forma exacta en la aritmética de 0 y 1**, y su isología la liga con las demás (De Morgan, ¬A ∨ B, la dualidad de ∀ y ∃).
2. **Lo que se pierde se repite entre sistemas.** ∃ pierde el testigo como la imagen pierde la forma inicial; ⊢ pierde la derivación como el límite pierde el camino. La recuperación también se repite: guardar antes lo que se va a perder.
3. **⊕ y ↔ se recuperan guardando una entrada; ∧, ∨ y → necesitan las dos.** Es el mismo grado de pérdida que separa CNOT de Toffoli.
4. **⊨ no es transformación sino isología en una sola dirección**: los modelos de Γ están dentro de los de φ, no al revés. La isología de dos direcciones es ≡ (sección 11). No toda la lógica cabe como transformación.
5. **Positivo y negativo coinciden en el anillo booleano.** La dualidad del signo desaparece en la lógica de dos valores; sería un hueco para reconciliar los dos sistemas (por probar).

## Fuentes de la sección 10

- Stanford Encyclopedia, "George Boole" y "The Algebra of Logic Tradition" (1 − x, x² = x, el + de Boole y Jevons): https://plato.stanford.edu/entries/boole/ y https://plato.stanford.edu/entries/algebra-logic-tradition/
- Stone, "The theory of representations for Boolean algebras", Trans. AMS 40 (1936)
- Stanford Encyclopedia, "Peirce's Deductive Logic" (Π y Σ): https://plato.stanford.edu/entries/peirce-logic/
- Jeff Miller, "Earliest Uses of Symbols of Set Theory and Logic" (∃ y ∀): https://mathshistory.st-andrews.ac.uk/Miller/mathsym/set/
- Stanford Encyclopedia, "Intuitionism in the Philosophy of Mathematics" (BHK): https://plato.stanford.edu/entries/intuitionism/
- Stanford Encyclopedia, "Logical Consequence" (⊨): https://plato.stanford.edu/entries/logical-consequence/
- Wadler, "Propositions as Types" (Curry, Howard): https://homepage.cs.uiowa.edu/~jgmorrs/eecs762f19/papers/wadler-ch.pdf
- Internet Encyclopedia of Philosophy, "Propositional Logic" y "Duality in Logic and Language": https://iep.utm.edu/propositional-logic-sentential-logic/ y https://iep.utm.edu/duality-in-logic-and-language/
- Stanford Encyclopedia, "Modal Logic: Origins" (Lewis): https://plato.stanford.edu/entries/logic-modal-origins/

## 11. Axiomas, dualidades y huecos (16 dic)

**Axiomas.** Frege, *Begriffsschrift* (1879): nueve axiomas con cuatro primitivos, el condicional, la negación, la generalidad y la identidad de contenido (≡); las reglas son modus ponens y la sustitución (corregido el 16 dic: decía tres primitivos y una sola regla). ∃ y las demás conectivas se definen a partir de ellos.

**Dualidades que definen los propios axiomas:**

- **∧ y ∨**, por De Morgan: ¬(A ∧ B) ≡ ¬A ∨ ¬B y ¬(A ∨ B) ≡ ¬A ∧ ¬B. Toda conectiva tiene su dual.
- **∀ y ∃:** ∀x φ ≡ ¬∃x ¬φ.
- **⊤ y ⊥**, el mayor y el menor del orden; el álgebra de Boole es dual de sí misma.
- **⊢ y ⊨**, derivar y valer, que coinciden en la lógica de primer orden (Gödel, completitud: tesis de 1929, publicada en 1930).

**Huecos, con su teorema:**

- **Validez indecidible** (Church y Turing, 1936): no hay procedimiento que decida si una fórmula de primer orden es válida.
- **La verdad no se define desde dentro** (Tarski, 1933 en polaco y 1936 en alemán): la verdad de la aritmética no se puede definir en la aritmética.
- **Incompletitud** (Gödel, 1931): vale para teorías como la aritmética de Peano, no para la lógica misma, que es completa.

**Tres símbolos que se confunden, en el MGT:**

| Símbolo | Nivel | Qué es | En el MGT |
| --- | --- | --- | --- |
| A ↔ B | Dentro del lenguaje | Una conectiva: da verdadero si A y B tienen el mismo valor | Transformación: produce una forma nueva, una proposición |
| A ≡ B | Fuera del lenguaje | Equivalencia lógica: A ≡ B si y solo si ⊨ A ↔ B | Isología de dos direcciones: el candidato más exacto |
| Γ ⊨ φ | Fuera del lenguaje | Consecuencia semántica: una relación entre un conjunto de fórmulas y una fórmula | Isología de una dirección |

La lógica no tiene un solo símbolo para lo que el MGT llama isología: tiene ≡ para la de dos direcciones y ⊨ para la de una. Las dos viven fuera del lenguaje, como las isologías viven entre los niveles de la línea.

**El signo en el anillo booleano** (la suma ya estaba en Schröder, Daniell, Bernstein y Zhegalkin; Stone, 1936, probó la equivalencia con las álgebras de Boole; corregido el 16 dic): todo elemento cumple x² = x. De ahí x + x = (x + x)² = x + x + x + x, así que x + x = 0, y cada elemento es su propio opuesto: −x = x. Equivale a que 1 + 1 = 0 (característica 2). En ese anillo x · y es "y", x + y es "o exclusivo", y x ∨ y = x + y + xy.

## Siguiente peldaño

Los dos sistemas se resumen en ../resumen.md. El siguiente sistema lo decide Dan.

## Fuentes de la sección 11

Wikipedia: "Begriffsschrift" https://en.wikipedia.org/wiki/Begriffsschrift · "Logical equivalence" https://en.wikipedia.org/wiki/Logical_equivalence · "Logical consequence" https://en.wikipedia.org/wiki/Logical_consequence · "Tarski's undefinability theorem" https://en.wikipedia.org/wiki/Tarski%27s_undefinability_theorem · "Entscheidungsproblem" https://en.wikipedia.org/wiki/Entscheidungsproblem · "Boolean ring" https://en.wikipedia.org/wiki/Boolean_ring · "Stone's representation theorem" https://en.wikipedia.org/wiki/Stone%27s_representation_theorem_for_Boolean_algebras

## Fuentes de las precisiones (16 dic)

Stone, "The representation of Boolean algebras", Bull. AMS 44 (1938), donde atribuye la suma a Schröder, Daniell, Bernstein y Zhegalkin: https://www.ams.org/bull/1938-44-12/S0002-9904-1938-06871-1/S0002-9904-1938-06871-1.pdf · Las demás vienen de la revisión de operadores (../operadores/), con sus fuentes en cada archivo.
