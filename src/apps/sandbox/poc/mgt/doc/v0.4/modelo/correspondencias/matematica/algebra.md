# MGT: correspondencias con el álgebra

2026-12-15 · Dan · MGT v0.10

Segunda rama del sistema matemático, después de la aritmética (aritmetica.md). Mismas marcas: **encaja**, **encaja con costo** o **no encaja**, y cada desencaje se anota como hueco, sin forzarlo.

## 1. Los elementos

| Álgebra | MGT | Encaje |
| --- | --- | --- |
| Incógnita (x) | Una forma inicial sin valor: el hueco con nombre | Encaja. El álgebra enfoca el hueco: le da forma antes de saber qué lo llena. Letras para las incógnitas y los parámetros desde Viète (1591) |
| Expresión (3x + 4) | Árbol de MGT con hojas sin valor | Encaja |
| Ecuación (3x + 4 = 19) | La forma final conocida y una forma inicial que falta | Encaja con costo. El igual ya no liga un resultado con su forma final: es una condición que deben cumplir las formas (hueco H4) |
| Resolver una ecuación | Reformar: de la forma final de vuelta a la forma inicial, hasta que el hueco desaparece | Encaja. Al llegar a x = 5 la incógnita se suelta: finalizar |
| Despejar (al-jabr) | Reformar paso a paso | Encaja. *Al-jabr*, en al-Juarismi (c. 820), es restaurar: pasar un término que resta al otro lado, donde vuelve a sumar |
| Identidad ((a + b)² = a² + 2ab + b²) | Isología total entre dos árboles: vale para toda forma | Encaja con costo: el MGT no dice para qué formas vale una isología (hueco H5) |
| Igualar a cero (P(x) = 0) | Igualar a cero del MGT | Encaja. Si un producto es cero, uno de sus factores lo es: cada raíz es un terreno (HF-8) |

## 2. Transformar una ecuación conserva o pierde información

Resolver es aplicar la misma transformación a los dos lados. Lo que hace cada transformación con las soluciones es exactamente lo que dice la sección Información del MGT:

| Transformación de los dos lados | ¿Conserva información? | Qué pasa con las soluciones | Cómo se recupera |
| --- | --- | --- | --- |
| Sumar o restar lo mismo | Conserva | Las mismas soluciones | Restar o sumar lo mismo |
| Multiplicar o dividir por un número distinto de cero | Conserva | Las mismas soluciones | La operación inversa |
| Elevar al cuadrado | Pierde el signo | Aparecen soluciones ajenas: √x = −2 da x = 4, que no la cumple | Comprobar cada candidata en la ecuación original |
| Dividir entre una expresión que puede valer cero | Pierde ese caso | Se pierden soluciones: de x² = x, dividir entre x deja x = 1 y pierde x = 0 | Resolver aparte el caso en que vale cero |
| Multiplicar por cero | Pierde todo | Toda forma cumple 0 = 0 | No se recupera desde 0 = 0: hay que volver a la ecuación de antes |

Una solución ajena es la información perdida que vuelve como candidata falsa; una solución perdida es la que se fue con el caso que se dividió. En los dos casos, saber qué paso perdió información dice dónde revisar (IN-02).

## 3. Lo perdido tiene forma exacta: el núcleo

Una transformación que conserva la estructura y pierde información (un homomorfismo) manda al cero exactamente lo que pierde. Ese conjunto es su **núcleo**.

- **Qué se pierde:** el núcleo, ni más ni menos. Dos formas iniciales dan la misma forma final si y solo si difieren en algo del núcleo.
- **Cómo se recupera:** todas las formas iniciales de una forma final son una de ellas más el núcleo. En Ax = b, las soluciones son una solución particular más cualquier x con Ax = 0.
- **Lo que no se recupera:** cuál de ellas fue. Para eso hace falta información de fuera (PR-2).

Es una versión formal de la idea de Dan, en su parte "si se detecta cómo se pierde, se podría saber cómo recuperarla": conocer el núcleo dice qué se puede recuperar y qué no. No prueba la otra parte, que lo perdido reconcilie.

## 4. Las estructuras clasifican transformaciones por sus inversas

| Estructura | Qué se puede reformar | Lectura en el MGT |
| --- | --- | --- |
| Grupo | Toda transformación tiene inversa | Un conjunto de transformaciones que conservan información |
| Anillo | La suma siempre; el producto no siempre | Una transformación reversible y otra que puede perder |
| Campo | Suma y producto, salvo dividir entre 0 | Todo se reforma menos una cosa, por construcción |
| Homomorfismo | Lo que no está en el núcleo | Isología que conserva la estructura y puede perder |
| Isomorfismo | Todo | Isología total (ya en el MGT) |

Un grupo de simetrías es el conjunto de transformaciones que dejan algo igual: la invariancia del MGT como estructura. Su enlace con la física (simetría y conservación, Noether, 1918) queda para el peldaño de física.

## 5. Las formas que llenaron huecos

| Hueco | Forma que lo llenó | Lo que costó |
| --- | --- | --- |
| Resolver la cúbica y la cuártica | Fórmulas por radicales (del Ferro, Tartaglia, Cardano y Ferrari; *Ars Magna*, 1545) | Pasar por los complejos aunque la raíz sea real (caso Bombelli, en consideraciones.md) |
| ¿Todo polinomio tiene raíz? | Sí, en los complejos: teorema fundamental del álgebra (Gauss, 1799) | Nada nuevo: los complejos de la aritmética bastan |
| La quíntica por radicales | **No existe** en general (Ruffini, 1799; Abel, 1824) | El hueco no se llenó con una forma: Galois (1832) estudió las transformaciones que permutan las raíces y dijo cuándo hay fórmula y cuándo no |
| Números más allá de los complejos | Cuaterniones (Hamilton, 1843), octoniones (Graves y Cayley, 1843–1845) | Los cuaterniones pierden la conmutatividad; los octoniones, también la asociatividad |

## 6. Lo que muestran

1. **El álgebra le da forma al hueco.** La incógnita es la pregunta del MGT escrita como forma, y resolver es reformar hasta que desaparece.
2. **La sección Información del MGT se cumple en las ecuaciones.** Las transformaciones que conservan información guardan las soluciones; las que pierden agregan soluciones ajenas o pierden soluciones.
3. **Lo que se pierde puede tener forma exacta.** El núcleo dice qué se pierde, va al cero y dice qué se puede recuperar.
4. **Las estructuras son formas de transformaciones.** Un grupo es una forma cuyos elementos son transformaciones. La frontera entre forma y transformador se borra (Q8).
5. **Sigue el patrón de la aritmética.** Cada extensión paga con otra distinción, y la escalera se acaba: Hurwitz (1898) mostró que con esas reglas solo hay cuatro: reales, complejos, cuaterniones y octoniones (dimensiones 1, 2, 4 y 8).
6. **Cuando el hueco no se puede llenar, se estudian las transformaciones que lo dejan.** Con la quíntica no se encontró la forma que faltaba: se encontró por qué faltaba, en el grupo de Galois. Es un tipo de respuesta que el MGT no nombra (IN-03).

## 7. Huecos

### Del MGT

- **H4. La igualdad como condición.** El MGT lee el igual como isología final: liga un resultado con su forma. En una ecuación el igual es una condición y la forma inicial es la que falta. Encaja leyéndolo como reformar, pero el MGT no distingue los dos usos del igual.
- **H5. Para qué formas vale una isología.** Una identidad vale para toda forma; una ecuación, para algunas; una desigualdad, para un terreno. El MGT no dice cuándo una isología vale para todo y cuándo para algo (Q12).
- **H6. Existir sin forma escribible.** La raíz de la quíntica existe (Gauss) pero no se escribe con radicales (Abel). El MGT tiene frontera ("la forma puede ser la solución o la jaula"), pero no distingue que algo exista de que se pueda escribir con las formas disponibles (Q13).
- **H3, más evidencia.** Un grupo es una forma hecha de transformaciones, y en los cuaterniones el orden de las formas iniciales cambia el resultado. Refuerza Q8.

### Del álgebra (huecos de diseño)

- **B1. Ninguna fórmula general por radicales para grado 5 o más.** No se puede llenar con esas formas; Galois lo convirtió en una forma nueva.
- **B2. La notación no marca qué pasos pierden información.** Una cadena de iguales no dice qué paso fue reversible (⇔) y cuál no (⇒), y por eso hay que comprobar las soluciones al final.
- **B3. El cero no tiene inverso en ningún campo.** No es una forma que falte: si 0 tuviera inverso, 0 sería igual a 1. Llenarlo obliga a romper la estructura (A1).
- **B4. La escalera de números se acaba en 8 dimensiones**, con esas reglas (Hurwitz).

## Siguiente peldaño

Cálculo, como pidió Dan; después álgebra lineal (calculo.md, algebra-lineal.md). La lógica es otro sistema de pensamiento (../logica/sistema.md).
