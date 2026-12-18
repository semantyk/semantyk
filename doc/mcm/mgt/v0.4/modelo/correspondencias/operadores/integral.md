# MGT: integral (∫)

2026-12-16 · Dan · MGT v0.10

Leibniz escribió ∫ como abreviatura de una suma de todas las partes, y declaró que la suma y la diferencia son recíprocas. Cauchy, Riemann y Lebesgue la redefinieron como un límite de sumas, cada uno partiendo algo distinto.

## 1. Definición original

| Quién | Cuándo | Obra | Qué declaró |
| --- | --- | --- | --- |
| Leibniz | 29 oct. 1675 (manuscrito) | *Analyseos tetragonisticae pars secunda* | "Utile erit scribi ∫ pro omnia": ∫ en lugar de *omn.*, una S larga de *summa* (Miller) |
| Leibniz | Junio de 1686 | *De geometria recondita*, *Acta Eruditorum* | Primera impresión de ∫; suma y diferencia son recíprocas |
| Newton | Escrito en 1671, impreso en 1736 | *Method of Fluxions*, problema II | Dada una ecuación con fluxiones, hallar la relación entre las cantidades |
| Cauchy | 1823 | *Résumé des leçons* | Para f continua, el límite de las sumas S es lo que se llama integral definida |
| Riemann | 1854 (habilitación); impresa por Dedekind en 1867 | "Ueber die Darstellbarkeit einer Function durch eine trigonometrische Reihe", §4 | Sumas con puntos intermedios arbitrarios; la integral es el límite A si no depende de cómo se elijan |
| Lebesgue | 1901 (nota); 1902 (tesis) | *Intégrale, longueur, aire*, *Annali di Matematica* | La integral se construye desde la medida de conjuntos |

> "summae & differentiae seu ∫ & d, reciprocae sunt" (Leibniz, 1686)
>
> Las sumas y las diferencias, o ∫ y d, son recíprocas.

> "Also zuerst: Was hat man unter ∫ₐᵇ f(x) dx zu verstehen?" (Riemann, §4)
>
> Entonces, primero: ¿qué se debe entender por ∫ₐᵇ f(x) dx?

- **Definición vigente:** dos. La integral definida es la de Riemann, o la de Lebesgue para funciones más generales; la indefinida es la familia de primitivas, F + C. Cauchy la definió solo para funciones continuas; Riemann quitó esa condición y pidió que el límite no dependa de la partición ni de los puntos; Lebesgue, para integrar funciones que Riemann no alcanza, partió con una medida.
- **Signo:** ∫, Leibniz (29 de octubre de 1675); dx después del signo, Leibniz (11 de noviembre de 1675). Newton usó una barra sobre la letra en *Quadratura curvarum* (1704), y Cajori dice que "was never popular, even in England".

## 2. Qué dice la definición y qué no

- **Dice:** Leibniz, la suma de todas las partes, y que ∫ deshace d. Riemann, el valor al que tienden las sumas, "wie auch δ und ε gewählt werden mögen": sin importar cómo se elijan las partes y los puntos.
- **No dice:** que la integral sea un área (es lectura de uso); qué funciones se pueden integrar (Riemann da la condición; Lebesgue, 1902, amplía la clase); que dos funciones que difieren en un punto tengan la misma integral (consecuencia de la definición, no parte de ella).

## 3. En el MGT

Lo que dice la definición va en la columna "Definición"; lo que corresponde al MGT es lectura nuestra.

| Componente | Definición (fuente) | Lectura nuestra |
| --- | --- | --- |
| Foco | Todas las partes, *omnia* (Leibniz) | Lo que se acumula sobre un intervalo |
| Fin (¿qué pregunta responde?) | ¿Qué se entiende por ∫ f(x) dx? (Riemann) | ¿Cuánto se junta en total? |
| Formas iniciales | f y el intervalo [a, b] | f, que ya es una transformación, y su terreno |
| Isologías iniciales | dx, el ancho de cada parte | La unidad de f por la unidad de x |
| Transformador | ∫ … dx | Agregar al extremo (calculo.md) |
| Transformación | El límite de las sumas S | Partir, sumar y llevar el ancho a cero |
| Isología final | El valor A al que tienden las sumas | El igual, y la condición de que A no dependa del camino |
| Forma final | Un número (definida); una familia F + C (indefinida) | Una distinción nueva sobre el foco: el total |
| Isología de fin | No la declara | El área, cuando el foco es una figura |

**Encaje:** encaja. Es la escala del MGT: de lejos una suma, de cerca infinitas partes. La definición de Riemann pide además que el resultado no dependa de cómo se parte: es la única de estas definiciones que declara el camino y le exige no importar (H7).

## 4. Qué pierde y cómo se recupera

| ¿Conserva o pierde? | Qué pierde | Cómo se recupera | Camino | Patrón |
| --- | --- | --- | --- | --- |
| Pierde, la definida | Cómo se repartía f: x y 1 − x dan 1/2 en [0, 1] | Otra medición: la integral sobre otros intervalos | Medir más | PR-2 |
| Pierde, la definida | Los valores de f en un punto | No se recupera desde el número | Ninguno | PR-7 |
| Conserva, ∫ seguida de d | Nada: derivar la primitiva devuelve f | La derivada | Invertir | |
| Pierde, d seguida de ∫ | La constante: queda F + C | Una condición inicial elige C | Elegir entre candidatas | PR-10 |

## 5. Dualidades

- **Las que declara la definición o sus axiomas:** suma y diferencia, recíprocas (Leibniz, 1686); el problema directo y el inverso (Newton); en Lebesgue, dos números cuyo valor común, cuando coinciden, es la medida del conjunto.
- **Las que leemos nosotros:** la parte infinitamente pequeña y la cantidad infinita de partes, que dan un total finito (Q1); en Lebesgue la medida aparece donde dos formas valen lo mismo, como la frontera de HF-3. Lectura nuestra.

## 6. Huecos

- **Del operador:** Cauchy (1823) no define la integral de funciones discontinuas; hay funciones que la integral de Riemann no alcanza, como la de Dirichlet (1829, según calculo.md; no verificado aquí), y por eso Lebesgue cambió lo que se parte; las integrales sobre intervalos infinitos necesitan otro límite.
- **Del MGT que muestra:** H8 y Q14 (una suma infinita con forma final); H7 (Riemann exige que el camino no importe, el MGT no dice cuándo importa); Q15 (cuánto pierde la integral definida); H3 (f es forma y transformación a la vez).

## 7. Para conversar con Dan

1. ¿El foco de la integral es la parte (dx) o el todo (*omnia*)?
2. Leibniz dice que ∫ y d son recíprocas, pero una pierde la constante y la otra no: ¿eso es transformar y reformar, o dos transformaciones distintas?
3. ¿Quieres tomar la exigencia de Riemann, que el camino no importe, como una forma para H7?

## Fuentes

- Primarias: Riemann, "Ueber die Darstellbarkeit…", ed. Wilkins: https://emis.univie.ac.at/classics/Riemann/Trig.pdf y ficha de 1867: https://eudml.org/doc/203787. Newton, *The Method of Fluxions* (1736): https://dn760107.eu.archive.org/0/items/methodoffluxions00newt/methodoffluxions00newt_hocr.html
- De referencia: J. Miller, "Earliest Uses of Symbols of Calculus" (∫, dx, Newton, Cajori): https://mathshistory.st-andrews.ac.uk/Miller/mathsym/calculus/. MAA Convergence, *De geometria recondita*: https://old.maa.org/node/641732. Il Giardino di Archimede (Florencia), "The Garden of Archimedes" (Cauchy, Riemann, Lebesgue): https://archimede.dimai.unifi.it/archimede/archimede_NEW_inglese/mostra_calcolo/guida/node42.html. MacTutor, "Henri Lebesgue": https://mathshistory.st-andrews.ac.uk/Biographies/Lebesgue/
