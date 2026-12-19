# Análisis: fórmulas históricas leídas como MGT

2026-12-15 · Dan. Quince igualdades conocidas, de campos distintos, descritas con los componentes del MGT v0.8.2. Se anota dónde encajan, dónde quedan forzadas y dónde aparecen el cero o el infinito.

**Alcance:** es una descripción hecha después del hecho. No prueba que el MGT ayude a descubrir; sirve para sacar hipótesis que luego se prueben con problemas nuevos. Lo general que sale está en modelo/consideraciones.md, marcado como hipótesis.

## Lectura por fórmula

| # | Fórmula (campo) | Foco | Formas iniciales → forma final | Transformador | Cero o infinito | Encaje |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | v = d/t (cinemática) | Un objeto que se mueve | d, t → v | División | t → 0 da la velocidad instantánea | Pleno |
| F2 | E = mc² (relatividad) | Un cuerpo en reposo | m, c² → E; c² sale de otro MGT (c, cuadrado) | Producto, anidado | No aparece | Pleno; c hace de isología entre unidades |
| F3 | PV = nRT (gases) | Un gas en equilibrio | P, V, n, T; como "PV − nRT = 0" no hay forma final distinguida | Producto | El gas real (van der Waals) recupera esta forma con a, b → 0 o V → ∞ | Parcial: la igualdad liga cuatro formas sin dirección |
| F4 | V = IR (circuitos) | Un conductor | I, R → V | Producto | R → 0 cortocircuito, R → ∞ circuito abierto: los dos terrenos | Pleno |
| F5 | a² + b² = c² (geometría) | Un triángulo rectángulo | a, b → c | Cuadrado y suma | Con un cateto en 0 el triángulo degenera en segmento | Forzado: no hay datos ni proceso; el igual es una demostración |
| F6 | dN/dt = rN(1 − N/K) (ecología) | Una población | N, r, K → la tasa dN/dt | Producto anidado | K → ∞ da el crecimiento exponencial de Malthus; N → 0 también | Parcial: la forma final es una tasa, es decir, el transformador de otro MGT |
| F7 | v = Vmax·S/(Km + S) (bioquímica) | Una enzima con su sustrato | S, Vmax, Km → v | Cociente | S → 0 da v lineal en S; S → ∞ da v = Vmax: dos terrenos en una forma | Pleno; Km es la frontera |
| F8 | H = −Σ p log p (información) | Una fuente de mensajes | las p de cada símbolo → H | Log, producto, suma, signo | p → 0: log p → −∞ y p·log p → 0; se define 0·log 0 = 0 | Pleno; el fin (comunicar) es explícito |
| F9 | P(H|E) = P(E|H)·P(H)/P(E) (probabilidad) | Una hipótesis | P(H) previa → P(H|E) posterior | La evidencia E | P(E) = 0 deja la igualdad sin valor: frontera | Pleno; calca la lectura de Dan del método científico |
| F10 | A = P(1 + r/n)^(nt) → P·e^(rt) (finanzas) | Un capital | P, r, n, t → A | Potencia anidada | n → ∞ produce una constante nueva, e | Pleno; el extremo crea una forma |
| F11 | f ∝ 1/r^s (Zipf, lingüística) | Las palabras de una lengua | el rango r → la frecuencia f | Potencia | r → ∞ lleva f a 0 | Parcial: se conoce la transformación, no el transformador |
| F12 | R0 = β/γ (epidemiología) | Un brote | β, γ → R0 | Cociente | R0 = 1 separa brote y extinción | Pleno; la frontera es un número |
| F13 | e^(iπ) + 1 = 0 (análisis) | Los números complejos | e, i, π, 1 → 0 | Potencia y suma | El 0 es la forma final | Forzado: no hay foco medido; el "= 0" junta cinco formas sin ser resultado de un proceso |
| F14 | n1·sen θ1 = n2·sen θ2 (óptica) | La luz al cruzar entre dos medios | θ1, n1, n2 → θ2 | Seno y cociente | Si n1/n2·sen θ1 > 1 no hay θ2: reflexión total | Pleno; la igualdad liga dos terrenos a través de una frontera |
| F15 | L = λW (colas, Little) | Un sistema con llegadas y esperas | λ, W → L | Producto | W → 0 vacía la cola | Pleno; vale con casi ningún supuesto |

## Dónde no encaja o queda forzado

1. **Sin foco medido (F5, F13).** En matemáticas pura no hay datos con qué cumplir el igual. La isología final es una demostración, no una medición. El MGT dice que el rigor verifica "que el igual se cumpla con los datos"; aquí tendría que decir "con los datos o con una demostración".
2. **Igualdades sin dirección (F3, F13, F14).** PV = nRT liga cuatro formas y cualquiera puede ser la final. El MGT pide formas iniciales y una forma final; estas igualdades son isologías entre formas, sin transformación de unas en otra.
3. **La forma final es una transformación (F6).** Una ecuación diferencial no da un estado, da una regla de cambio. Encaja si se lee como un MGT cuya forma final es el transformador de otro MGT; el MGT lo permite ("todo es forma"), pero no lo dice.
4. **Transformación sin transformador (F11).** La ley de Zipf describe muy bien y no explica por qué. El MGT la lee igual de bien que a una ley con mecanismo: describir no distingue entre explicar y ajustar.
5. **El papel de las constantes (F2, F3).** El MGT pone las constantes entre las formas iniciales. En F2 y F3, c y R no son del foco: convierten una unidad en otra. Hacen de isología, no de forma.

## Dónde aparecen el cero y el infinito

- **Reconciliar por un extremo** (F3, F6, F7, F10): en los cuatro, la forma nueva recupera a la vieja llevando algo a 0 o a ∞, y cada ∞ se puede escribir como un 0 de su inversa (1/K, 1/n, a y b → 0). No apareció ningún caso que necesite el infinito y no se pueda escribir con un cero (Q1).
- **El extremo que crea** (F10): llevar n a infinito no recupera una forma vieja; produce una constante nueva. Llevar al extremo también puede descubrir.
- **Completar con el extremo** (F8): definir 0·log 0 = 0 hace que la regla valga sin excepción. Es la operación candidata de Q3, usada de rutina.
- **El cero como forma final** (F13, F3 escrita como "= 0"): igualar a cero vuelve la igualdad una pregunta por sus raíces. En el gas real, la ecuación cúbica en V tiene tres raíces donde coexisten líquido y gas: cada raíz es un terreno.
- **La frontera como cociente igual a 1** (F7, F12, F14): Km = S, β = γ, n1·sen θ1 = n2. Donde dos términos valen lo mismo está la frontera; el cociente que los compara, llevado a 0 o a ∞, da cada terreno.
