# MGT: correspondencias con la aritmética

2026-12-15 · Dan · MGT v0.10

Primera rama del sistema matemático (sistema.md). Dan propuso corresponder la aritmética, luego el álgebra, y así, hasta tener las correspondencias para traducir y transformar entre sistemas, y para ver los huecos del diseño mismo de las matemáticas. Cada correspondencia dice si **encaja**, **encaja con costo** o **no encaja**. Donde no encaja, se anota como hueco del MGT o de la aritmética; no se fuerza.

## 1. Los elementos

| Aritmética | MGT | Encaje |
| --- | --- | --- |
| La unidad | Foco | Encaja. Dan (15 dic): "El foco es la unidad, no? El 2 es la forma que une o agrega a dos unidades. El 3 es la forma que une o agrega a tres." Es la definición de Euclides (*Elementos*, libro VII): el número es "una multitud compuesta de unidades". Al aplicarla, la unidad es lo que se cuenta (las manzanas) |
| Contar | Conformar: del foco a la forma inicial | Encaja. Contar enfoca las unidades y desenfoca cuál es cuál: "3" ya no dice qué tres. Pierde información |
| Número | Forma | Encaja |
| Qué es la unidad ("3 manzanas") | Isología inicial | Encaja al aplicarla: dice qué se cuenta como unidad |
| Cero | La cantidad de nada; para Dan, la expresión potencial de todos los números | Encaja. Fue un hueco: hubo cuentas sin forma para "nada" hasta que el cero se usó como número (Brahmagupta, 628). Dan (15 dic, noche): el 0 "no es vacío, es la expresión potencial de todos los números", y no es el fondo; reemplaza la hipótesis de que lo fuera (Q1) |
| Operador (+, −, ×, ÷) | Transformador | Encaja, con una ambigüedad (hueco H3) |
| Aplicar el operador | Transformación | Encaja |
| Signo igual | Isología final | Encaja |
| Resultado | Forma final | Encaja con costo: en la identidad (a + 0 = a) la forma final no es una distinción nueva (hueco H2) |
| Expresión con varias operaciones | Árbol de MGT | Encaja: cada operador es un nodo, cada operando una rama; la jerarquía de operaciones dice qué nodo va abajo |
| Fin | Fin | En aritmética pura no hay fin: se conserva lo que conservan sus reglas. El fin aparece al elegir, por ejemplo una raíz principal (sección 4) |

## 2. Las operaciones

| Operación | Desde cerca | ¿Conserva información? | Reformar | Hueco que abre | Forma que lo llenó |
| --- | --- | --- | --- | --- | --- |
| Sumar a + b | Contar a partir de a, b veces | Con a y b como formas iniciales, **pierde**: 5 sale de 2 + 3 y de 1 + 4. Con b fijo como transformador (+3), **conserva** | Restar, con uno de los sumandos agregado | Ninguno en los naturales | |
| Restar a − b | Inversa de sumar | Igual que sumar | Sumar | 3 − 5 no tiene forma en los naturales | Negativos (Nueve capítulos, China, s. II a. C.–I d. C.; reglas de Brahmagupta, 628; aceptados en Europa hasta los s. XVII–XIX) |
| Multiplicar a × b | Sumar a, b veces: una cadena de sumas vista de lejos | Con dos formas iniciales, **pierde** (6 = 2 × 3 = 1 × 6). Con b fijo y distinto de cero, **conserva**. Por cero, **pierde todo**: toda forma va a 0 | Dividir | Ninguno en los naturales | |
| Dividir a ÷ b | Inversa de multiplicar | Igual que multiplicar | Multiplicar | 7 ÷ 2 no tiene forma en los enteros | Racionales (fracciones egipcias, papiro de Rhind, c. 1650 a. C.) |
| | | | | a ÷ 0 no tiene forma | **Abierto.** La recta proyectiva y la esfera de Riemann (s. XIX) dan a ÷ 0 = ∞ si a ≠ 0, pero 0 ÷ 0 sigue sin forma, y ∞ + ∞ y 0 × ∞ quedan sin definir |
| Potencia aⁿ | Un producto de n factores iguales a a | **Pierde**: en los naturales, 16 sale de 2⁴ y de 4², y desde 16 no se sabe ni la base ni el exponente; con los negativos, 9 sale de 3² y de (−3)² (precisado el 16 dic) | Dos: la raíz recupera la base y el logaritmo recupera el exponente | Ninguno con exponentes naturales | |
| Raíz ⁿ√a | Inversa de la potencia, hacia la base | Igual que la potencia | Potencia | √2 no tiene forma en los racionales | Irracionales (tradición pitagórica, s. V a. C.; Eudoxo; Dedekind, 1872) |
| | | | | √−1 no tiene forma en los reales | Complejos (Cardano, 1545; Bombelli, 1572; plano de Wessel, Argand y Gauss, 1799–1831) |
| | | | | √9 tiene dos formas, 3 y −3 | Una convención: la raíz principal (sección 4) |
| Logaritmo logₐ x | Inversa de la potencia, hacia el exponente | Igual que la potencia | Potencia | log de un negativo o de 0 | Complejos y valores múltiples (Euler, s. XVIII); log 0 se lleva a −∞ |

## 3. Lo que muestran

1. **Los huecos aparecen al reformar, no al transformar.** Sumar, multiplicar y elevar no salen nunca de los naturales; restar, dividir, sacar raíz y logaritmo sí. Cada clase nueva de número llenó el hueco de una inversa.
2. **Cada forma nueva reconcilió una inversa con su operación** (TR-01). Los negativos permiten restar siempre; los racionales, dividir; los irracionales y los complejos, sacar raíz. Coincide con la hipótesis de Dan: las formas que faltaban eran las que reconciliaban.
3. **Cada forma nueva pagó con otra distinción.** Los complejos pierden el orden (no hay mayor ni menor entre i y 1). Agregar ∞ pierde reglas de la suma y el producto. Llenar un hueco desenfoca otra cosa.
4. **Que una transformación pierda información depende de qué se toma como forma inicial y qué como transformador.** a + b pierde si a y b son formas iniciales; +3 aplicado a a conserva. El MGT no fija esa partición (hueco H3).
5. **Reformar no es único.** Con formas iniciales que no se pueden intercambiar (base y exponente, minuendo y sustraendo), hay una reforma por cada forma inicial que se quiera recuperar: raíz y logaritmo.
6. **La escala del MGT encaja con la escalera de operaciones.** Multiplicar es una cadena de sumas vista de lejos, y la potencia, una cadena de productos. El siguiente peldaño (tetración, aⁿ repetido) ya no tiene inversas de uso común: la escalera se queda sin formas arriba.

## 4. Donde decide el fin

La aritmética elige entre formas posibles por convención, y elegir es lo que hace el fin al **confinar** la forma final:

- **Raíz principal:** de 3 y −3 se toma 3.
- **0⁰:** vale 1 en combinatoria y álgebra, y queda indeterminado en el análisis de límites. El valor depende del fin.
- **Redondear:** el fin dice qué cifras sobreviven.

## 5. Huecos

### Del MGT (no encaja o encaja con costo)

- **H1. El foco en aritmética pura.** Respondido en parte por Dan: el foco es la unidad, y cada número es la forma que agrega unidades. La aritmética pura no pierde el foco: lo reduce a la unidad sin decir de qué. Dan añade que la unidad es "**una** forma del fondo", y que no sabe si es la fundamental, "porque su significado es la unidad misma", mientras las formas de otros sistemas suman significado a su naturaleza unitaria. Para Dan, el 0 es la expresión potencial de todos los números y no el fondo (Q1). Siguen abiertos si la unidad es la forma fundamental y si abstraer es desenfocar la isología inicial (Q10).
- **H2. La identidad.** a + 0 = a y a × 1 = a son transformaciones que no cambian nada. El MGT dice que la forma final resignifica y es una distinción nueva; aquí no lo es. O el MGT admite transformaciones que conservan todo y no distinguen nada, o la identidad no es una transformación.
- **H3. Roles de las formas iniciales y lugar del transformador.** Respondido en parte por Dan: en a + b las dos son formas iniciales, y la suma es "la disolución de una forma en la otra, sin perder el/los foco(s)"; se pierde de qué forma venía cada unidad. En a + b no hay nada que diga cuál es forma inicial y cuál es parte del transformador, y de eso depende si se pierde información. El MGT trata las formas iniciales como iguales; la resta, la división y la potencia necesitan roles distintos (Q8).

### De la aritmética (huecos de diseño)

- **A1. Dividir entre cero:** sigue abierto. Cada forma que lo llena desenfoca otra regla.
- **A2. Indeterminaciones:** 0 ÷ 0, ∞ − ∞, 0 × ∞ y 0⁰ no tienen forma única; se deciden por fin o por límite.
- **A3. La escalera se acaba:** por encima de la potencia las operaciones existen, pero sus inversas no tienen forma de uso común.

## Siguiente peldaño

Álgebra: la incógnita, la igualdad como condición y no como resultado, y las estructuras (grupo, anillo, campo) como formas que dicen qué inversas existen.
