# MGT: derivada (f′, dy/dx)

2026-12-16 · Dan · MGT v0.10

La derivada tiene cuatro definiciones originales: una velocidad (Newton), una razón entre diferencias (Leibniz), un coeficiente de una serie (Lagrange) y un límite (Cauchy), que es la vigente.

## 1. Definición original

| Quién | Cuándo | Obra | Qué declaró |
| --- | --- | --- | --- |
| Newton | Escrito en 1671, impreso en 1736 | *Method of Fluxions*, trad. de Colson | Las cantidades que crecen son "fluentes"; sus velocidades, "fluxiones", con letras punteadas |
| Leibniz | 11 nov. 1675 (manuscrito); oct. 1684 | *Nova methodus pro maximis et minimis*, *Acta Eruditorum* | dx es una recta arbitraria; dy, la que guarda con dx la razón de la ordenada a la subtangente |
| Lagrange | 1772; 1797 | "Sur une nouvelle espèce de calcul"; *Théorie des fonctions analytiques* | "Fonction dérivée": el coeficiente de i en el desarrollo de f(x + i); notación f′x |
| Cauchy | 1823 | *Résumé des leçons*, tercera lección | El límite de la razón de las diferencias; lo llama "fonction dérivée" |

> "Fluents, or Flowing Quantities [...] Fluxions, or simply Velocities or Celerities [...] I shall represent by the same Letters pointed thus" (Newton, 1736, §60; fragmentos, con la ortografía modernizada: el escaneo trae "fimply" y "fhall".)
>
> Fluentes, o cantidades que fluyen; fluxiones, o simplemente velocidades o celeridades, que representaré con las mismas letras con un punto.

> "Cette limite, lorsqu'elle existe, a une valeur déterminée pour chaque valeur particulière de x [...] on donne à la nouvelle fonction le nom de fonction dérivée." (Cauchy, 1823)
>
> Ese límite, cuando existe, tiene un valor determinado para cada valor particular de x; a la nueva función se le da el nombre de función derivada.

- **Definición vigente:** la de Cauchy, con la desigualdad ε-δ. Su primera demostración ε-δ está en estas lecciones (Miller). Lagrange lo quería "dégagé de toute considération d'infiniment petits, d'évanouissants, de limites et de fluxions" (subtítulo, ed. de 1813); Cauchy volvió al límite.
- **Signo:** los puntos, Newton; dx, dy y dx/dy, Leibniz (manuscrito del 11 de noviembre de 1675); ψ′ (1770) y f′x (1797), Lagrange.

## 2. Qué dice la definición y qué no

- **Dice:** Newton, la velocidad con que fluye una cantidad, y el problema de hallar la relación de las fluxiones dada la de las fluentes. Leibniz, una razón entre dos líneas. Lagrange, un coeficiente. Cauchy, un límite que puede no existir.
- **No dice:** si el incremento es algo o nada; Berkeley (1734) lo objetó: "Hitherto I have supposed [...] that o is something", y luego se lo hace desaparecer. No dice que toda función tenga derivada: Lagrange creyó haber probado que toda función tiene desarrollo en serie (Grabiner); el contraejemplo e^(−1/x²) que suele atribuirse a Cauchy no lo verifiqué.

## 3. En el MGT

Lo que dice la definición va en la columna "Definición"; lo que corresponde al MGT es lectura nuestra.

| Componente | Definición (fuente) | Lectura nuestra |
| --- | --- | --- |
| Foco | Cantidades que fluyen (Newton); una curva (Leibniz) | Lo que cambia, con su variable |
| Fin (¿qué pregunta responde?) | Velocidades (Newton); tangentes, máximos y mínimos (título de Leibniz, 1684) | ¿Qué tan rápido cambia, aquí? |
| Formas iniciales | La fluente; la función f | f, que ya es una transformación |
| Isologías iniciales | x y su incremento o, dx o i | La unidad de la variable y la de la función |
| Transformador | Fluxión, d, ′ | El operador que transforma una transformación (calculo.md) |
| Transformación | El límite de la razón (Cauchy) | Llevar Δy y Δx a cero a la vez sin perder su razón |
| Isología final | dy/dx = f′(x) | El signo igual |
| Forma final | La "fonction dérivée" | Otra función, con unidad de f entre unidad de x |
| Isología de fin | La tangente (Leibniz, 1684) | Igualar a cero la derivada busca máximos y mínimos |

**Encaje:** encaja con costo. La transformación es un límite y su forma final depende del camino por el que Δx llega a cero (H7); la forma inicial y la final son transformaciones (H3).

## 4. Qué pierde y cómo se recupera

| ¿Conserva o pierde? | Qué pierde | Cómo se recupera | Camino | Patrón |
| --- | --- | --- | --- | --- |
| Pierde | Las constantes: f y f + 5 dan la misma derivada | Integrar da la familia F + C; una condición de fuera elige C | Elegir entre candidatas | PR-10 |
| Conserva el camino | 0/0 no tiene valor, la razón sí | Guardar cómo tienden a cero los dos | Guardar antes | PR-13 |
| Pierde lo no local | La función lejos del punto | La serie de Taylor, no siempre (calculo.md, C5) | Expandir | PR-1 |
| No existe | En puntos sin tangente | No se recupera desde la derivada | Ninguno | nuevo |

## 5. Dualidades

- **Las que declara la definición o sus axiomas:** fluente y fluxión, con dos problemas, directo e inverso (Newton); diferencia y suma, "summae & differentiae seu ∫ & d, reciprocae sunt" (Leibniz, 1686); algo y nada en el incremento, como objeción (Berkeley, 1734).
- **Las que leemos nosotros:** Δy y Δx van los dos a 0 y su razón queda finita; el cociente es la forma compartida que sobrevive al extremo (Q1). Igualar a cero la derivada es el cero del MGT buscando terrenos (HF-8). Lectura nuestra.

## 6. Huecos

- **Del operador:** el infinitesimal sin definir de 1684 a 1821 (calculo.md, C1), que Berkeley (1734) llamó "Ghosts of departed Quantities"; funciones continuas sin derivada en ningún punto (Weierstrass, 1872, según calculo.md; no verificado aquí).
- **Del MGT que muestra:** H7 y Q14 (el camino); H3 y Q8 (transformar transformaciones); H5 y Q12 (ε-δ necesita "para todo" y "existe"); que haya cuatro definiciones originales para un solo operador: por nombrar.

## 7. Para conversar con Dan

1. ¿Cuál de las cuatro definiciones quieres como la "más pura": la velocidad de Newton, la razón de Leibniz, el coeficiente de Lagrange o el límite de Cauchy?
2. El "algo que luego es nada" de Berkeley, ¿es para ti una forma volviendo al fondo?

## Fuentes

- Primarias: Newton, *The Method of Fluxions* (Colson, 1736), escaneo de archive.org: https://dn760107.eu.archive.org/0/items/methodoffluxions00newt/methodoffluxions00newt_hocr.html. Cauchy, *Résumé des leçons* (1823), *Œuvres*, sér. II, t. IV: https://lillonum.univ-lille.fr/files/original/6ee2fecedb1177132034856386c67ce09a422552.pdf. Berkeley, *The Analyst* (1734): https://homepages.uc.edu/~martinj/The%20Infinite/Refrence%20Papers/Berkeley_The_Analyst.pdf. Título de la *Théorie* (ed. 1813): Online Books Page, entrada de Lagrange.
- De referencia: J. Miller, "Earliest Uses of Symbols of Calculus": https://mathshistory.st-andrews.ac.uk/Miller/mathsym/calculus/ y "Words (D)", DERIVATIVE: https://mathshistory.st-andrews.ac.uk/Miller/mathword/d/. MAA Convergence sobre *Nova methodus*: https://old.maa.org/node/641731 y sobre Lagrange: https://old.maa.org/node/117712. Kutateladze, la definición de dy (1684): https://arxiv.org/abs/math/0701068. J. Grabiner, sobre Lagrange: https://abel.math.harvard.edu/~knill/teaching/summer2014/exhibits/lagrange/grabiner.pdf
