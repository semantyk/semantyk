# MGT: correspondencias con el álgebra lineal

2026-12-15 · Dan · MGT v0.10

Cuarta rama del sistema matemático, después de la aritmética, el álgebra y el cálculo. Mismas marcas: **encaja**, **encaja con costo** o **no encaja**, y cada desencaje se anota como hueco, sin forzarlo.

## 1. Los elementos

| Álgebra lineal | MGT | Encaje |
| --- | --- | --- |
| Vector | Forma | Encaja |
| Base y coordenadas | Una carta desde la que se escribe la forma | Encaja con costo. El vector es el mismo; sus coordenadas cambian con la base. El MGT no distingue una forma de cómo se escribe (hueco H10) |
| Cambio de base | Isología entre dos escrituras de la misma forma | Encaja |
| Transformación lineal | Transformación que respeta sumar y escalar | Encaja. Es la superposición: transformar las partes y sumar da lo mismo que sumar y transformar |
| Matriz | La forma de una transformación en una base | Encaja con costo: la transformación también es una forma, y cambia con la carta (H3, Q8) |
| Matrices semejantes (P⁻¹AP) | La misma transformación vista desde otra base | Encaja: isología entre transformaciones |
| Sistema Ax = b | Reformar: de la forma final b a la forma inicial x | Encaja. Tres casos: una solución, ninguna o infinitas (sección 3) |
| Linealizar | La derivada es la mejor transformación lineal cerca de un punto | Encaja. Une este peldaño con el cálculo |

## 2. Cuánto se pierde

En la aritmética y el álgebra, una transformación conserva o pierde información. El álgebra lineal mide cuánto.

- **Rango y nulidad (siglo XIX; Sylvester, 1884).** dimensión de entrada = rango + nulidad. Lo que entra es lo que sobrevive (la imagen) más lo que se pierde (el núcleo), contado en dimensiones. Es un balance exacto de información.
- **Determinante (Seki y Leibniz, 1683–1693; Cramer, 1750).** Nació para eliminar incógnitas de un sistema de ecuaciones; leerlo como volumen es de Lagrange (1773), según la revisión de operadores, que no verifiqué en el texto de Lagrange (precisado el 16 dic). Mide cuánto cambia el volumen. Distinto de cero: la transformación conserva y tiene inversa. Cero: aplasta al menos una dimensión y pierde.
- **Valores singulares (Beltrami, 1873; Jordan, 1874).** Toda matriz es girar, estirar y girar. Cada dirección tiene su factor: cero es lo perdido, pequeño es lo casi perdido, grande es lo conservado. Dice cuánto se pierde y en qué dirección.

| Transformación | ¿Conserva información? | Qué pierde |
| --- | --- | --- |
| Rotación o reflexión | Conserva todo, también las distancias | Nada |
| Escalar por un número distinto de cero | Conserva | Nada |
| Proyección (P² = P) | Pierde | Lo perpendicular a donde proyecta (PR-5) |
| Determinante cero | Pierde | Su núcleo |
| Mal condicionada (Turing, 1948, nombró el número de condición) | Conserva en teoría, pierde en la práctica | El ruido se amplifica en las direcciones casi perdidas |

## 3. Reformar cuando se perdió: el fin elige

Ax = b tiene tres casos, y cada uno es una situación del MGT:

- **Una solución:** la transformación conserva; reformar es invertir.
- **Infinitas:** se perdió el núcleo. Las soluciones son una más el núcleo (algebra.md, sección 3).
- **Ninguna:** b está fuera de la imagen. La forma final que se busca no se puede alcanzar con esa transformación.

En los dos últimos, la pseudoinversa (Moore, 1920; Penrose, 1955) reforma de todos modos, eligiendo con un criterio: de las infinitas, la más pequeña; si no hay ninguna, la más cercana. Es **reformar con fin**: cuando la información no basta, el fin decide qué forma inicial devolver.

Los mínimos cuadrados (Legendre, 1805; Gauss, 1809) son el mismo acto con datos de sobra y ruido. Gauss dijo haberlos usado para predecir en 1801 dónde reaparecería Ceres, perdido detrás del Sol con pocas observaciones; lo encontraron donde dijo. Una forma perdida recuperada por reformar con fin.

## 4. Lo que no cambia: los vectores propios

Un vector propio es una dirección que la transformación no gira: solo la estira. Son las invariancias de la transformación.

- **En la base de vectores propios, la transformación es lo más simple posible:** estirar cada eje por separado. Elegir la carta correcta simplifica la transformación, como la carta correcta en la esfera de Riemann deja de hacer especial al infinito (calculo.md, sección 4).
- **No toda transformación tiene esa carta.** Un corte (una cizalla) no tiene base de vectores propios; lo más simple que se logra es la forma de Jordan (1870) (L2).
- **Los valores propios no cambian con la base.** Lo que no depende de la carta es lo que pertenece a la transformación.

## 5. Las formas que llenaron huecos

| Hueco | Forma que lo llenó | Qué pagó |
| --- | --- | --- |
| Resolver sistemas de muchas ecuaciones | Eliminación (en China, *Nueve capítulos*, c. siglo I; Gauss) y determinantes | Nada nuevo: es reformar paso a paso |
| Sistemas sin solución exacta | Mínimos cuadrados y pseudoinversa | Elegir un criterio: la respuesta depende del fin |
| Transformaciones sin base simple | Forma de Jordan (1870) | Bloques que no se separan |
| Dimensión infinita | Espacios de Hilbert (Hilbert, 1904–1910; von Neumann, 1929), donde vive la mecánica cuántica | Varios teoremas dejan de valer (L4) |

## 6. Lo que muestran

1. **Perder información tiene medida.** Rango, nulidad, determinante y valores singulares dicen cuánto se pierde y en qué dirección. El MGT solo distingue conserva y pierde (Q15).
2. **El balance es exacto.** Lo que entra es lo que sobrevive más lo que se pierde. Nada desaparece sin contarse.
3. **La forma y su escritura son cosas distintas.** El vector no cambia; sus coordenadas sí. Lo que vale en toda carta es lo invariante (Q7).
4. **Cuando la información no basta, el fin elige.** La pseudoinversa y los mínimos cuadrados reforman con un criterio.
5. **Las transformaciones también son formas.** Una matriz se suma, se multiplica y cambia de base (Q8).

## 7. Huecos

### Del MGT

- **H9. Cuánto se pierde.** El MGT dice si una transformación conserva o pierde información, no cuánto ni en qué dirección. El álgebra lineal lo mide (Q15).
- **H10. La forma y su carta.** El MGT no distingue una forma de su escritura en una carta. Elegir la base se parece a enfocar, pero el MGT no lo dice. Refuerza Q7: si la dualidad está en la carta, lo que reconcilia es lo invariante.
- **H3, más evidencia.** Una matriz es la forma de una transformación (Q8).

### Del álgebra lineal (huecos de diseño)

- **L1. Solo lo lineal.** La superposición vale solo para transformaciones lineales. Lo no lineal se linealiza cerca de un punto y se pierde lo demás.
- **L2. No toda transformación tiene una carta simple** (forma de Jordan).
- **L3. Invertible en el papel, con pérdida en la práctica.** Una matriz mal condicionada tiene inversa y aun así pierde información con el ruido. La frontera entre conservar y perder no es nítida.
- **L4. En dimensión infinita** el balance de rango y nulidad deja de ser una cuenta, y hay transformaciones sin ningún valor propio.

## Siguiente peldaño

El sistema matemático se resume en sistema.md. El siguiente sistema es el lógico (../logica/sistema.md), que H5 (cuantificadores) pide desde el álgebra.
