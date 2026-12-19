# MGT: menor o igual (≤)

2026-12-16 · Dan · MGT v0.10

a ≤ b afirma que a es menor que b o igual a b. Como relación, ≤ es reflexiva, antisimétrica y transitiva sobre un conjunto; no produce un objeto nuevo, liga dos que ya existen.

## 1. Definición original

| Quién | Cuándo | Obra | Qué declaró |
| --- | --- | --- | --- |
| Euclides (teoría atribuida a Eudoxo) | c. 300 a. C. | *Elementos*, V, def. 4, 5 y 7 | Mayor, igual y menor entre magnitudes se usan sin definir; con ellos se definen razón igual y razón mayor |
| Harriot (póstumo, editado por Warner) | 1631 | *Artis Analyticae Praxis* | Los signos > y < |
| Peirce | 1870 y 1880 | DNLR; "On the Algebra of Logic" | Un signo que junta = y < para la inclusión; la cópula cumple el principio de identidad y es transitiva, y A = B es lo mismo que A < B y B < A |
| Dedekind | 1872 | *Stetigkeit und irrationale Zahlen* | Leyes del orden de los racionales (si a > b y b > c, entonces a > c) y orden de los reales por cortaduras |
| Cantor | 1895 | Obra no verificada | Primera definición precisa de conjunto totalmente ordenado (EoM) |
| Hausdorff | 1914 | *Grundzüge der Mengenlehre* | Primera formulación clara de conjunto parcialmente ordenado (EoM) |

> Signum minoritatis ut a < b significet a minorem quam b. (Harriot, 1631)
>
> Signo de minoridad, para que a < b signifique a menor que b.

- **Definición vigente:** un orden parcial es una relación reflexiva, antisimétrica y transitiva; es total si todo par es comparable, y entonces vale la tricotomía. Euclides no pone la tricotomía entre sus nociones comunes (Joyce). La Encyclopedia of Mathematics dice que Leibniz consideró estos axiomas hacia 1690; no lo verifiqué en la fuente primaria.
- **Signo:** < y > en Harriot (1631), aunque los signos no aparecen en sus manuscritos (Seltman y Mizzy). Wallis (1670) puso una barra encima; Bouguer (1734), dos barras debajo (≦, ≧). Quién introdujo la forma de una barra debajo (≤): no verificado.

## 2. Qué dice la definición y qué no

- **Dice:** ≤ es una relación entre dos elementos de un conjunto. Peirce define la igualdad con ella: dos direcciones de ≤ hacen =.
- **No dice:** cuánto mayor es b. Que todo par sea comparable (eso es orden total, Cantor). Que ≤ respete la suma o el producto (eso es campo ordenado, otra definición). Que dé verdadero o falso como salida: esa es la función característica de la relación, una lectura posterior.

## 3. En el MGT

Lo que dice la definición va en la columna "Definición"; lo que corresponde al MGT es lectura nuestra.

| Componente | Definición (fuente) | Lectura nuestra |
| --- | --- | --- |
| Foco | Un conjunto (Hausdorff); magnitudes de un mismo género (Euclides) | Los elementos que se comparan |
| Fin (¿qué pregunta responde?) | No lo declara | ¿Va a antes que b, o es b? |
| Formas iniciales | Los dos elementos a y b | Dos formas que ya existen |
| Isologías iniciales | Pertenecer al conjunto ordenado | Que a y b se midan con lo mismo |
| Transformador | Ninguno: es una relación, no una operación | No hay |
| Transformación | Ninguna | No hay forma nueva |
| Isología final | La relación misma, a ≤ b | Isología de una dirección entre a y b |
| Forma final | Ninguna | La relación entera, el conjunto de sus pares, es una forma |
| Isología de fin | No la declara | Si a ≤ b se cumple |

**Encaje:** encaja como isología, no como transformación. Igual que ⊨ en logica/sistema.md: liga dos formas sin producir una tercera, y tiene dirección; la de dos direcciones es =, como ≡ lo es de ⊨. Verdadero o falso sale solo si se le agrega la función característica, y esa sí es transformación: en la lógica de dos valores, A → B vale 1 si y solo si A ≤ B.

## 4. Qué pierde y cómo se recupera

| ¿Conserva o pierde? | Qué pierde | Cómo se recupera | Camino | Patrón |
| --- | --- | --- | --- | --- |
| Pierde | Si fue < o fue = | Preguntar también b ≤ a: las dos dan = (Peirce) | Elegir con información de fuera | PR-7 |
| Pierde | Cuánto mayor: 1 ≤ 2 y 1 ≤ 100 dicen lo mismo | Comparar con todas las medidas: Euclides V, def. 5, y la cortadura de Dedekind fijan una magnitud por sus comparaciones | Guardar antes | Nuevo: pasar al orden pierde el tamaño, el inverso de PR-11 |
| Pierde | En un orden parcial, si dos formas son incomparables o solo no se compararon | Comprobar las dos direcciones | Elegir con información de fuera | Nuevo |

La segunda recuperación es exacta en la definición: dos razones son iguales si con todos los múltiplos "alike exceed, are alike equal to, or alike fall short of" (Euclides V, def. 5, ed. Joyce). Infinitas comparaciones devuelven la magnitud que una sola pierde. Leerlo como recuperación es nuestro.

## 5. Dualidades

- **Las que declara la definición o sus axiomas:** mayor y menor (Harriot nombra los dos signos juntos); a ≤ b y b ≤ a, que juntas dan = (Peirce, antisimetría); comparable e incomparable en el orden parcial.
- **Las que leemos nosotros:** < y > como el mismo orden leído desde cada extremo; = donde las dos direcciones se encuentran.

## 6. Huecos

- **Del operador:** el orden parcial no decide si dos elementos son comparables. Los racionales tienen cortaduras sin racional que las produzca (Dedekind, 1872). Que ℂ no admite un orden compatible con sus operaciones: autor y año, no verificados.
- **Del MGT que muestra:** una desigualdad vale para un terreno (H5, Q12); el igual como condición (H4); isologías con dirección, que el MGT no distingue de las de dos direcciones (por nombrar, ya visto en ⊨); dos formas que no se comparan sin chocar (por nombrar).

## 7. Para conversar con Dan

1. ¿Una isología del MGT tiene dirección, o toda isología es de ida y vuelta, como =?
2. Dos formas incomparables, ¿están en focos distintos o en el mismo foco sin carta común?
3. ¿Recuperar una magnitud con infinitas comparaciones es un camino general del MGT o solo de los números?

## Fuentes

- Euclides, *Elementos* V, def. 4, 5 y 7, ed. D. E. Joyce: https://mathcs.clarku.edu/~djoyce/elements/bookV/defV5.html y https://mathcs.clarku.edu/~djoyce/elements/bookV/defV7.html
- Peirce, "On the Algebra of Logic" (1880), cap. I §2–4 y cap. II §2: https://www.unav.es/gep/OnTheAlgebraOfLogicCSP1880.pdf
- Dedekind, *Continuity and Irrational Numbers* (trad. Beman), secc. I, III y IV: https://www.gutenberg.org/files/21016/21016-pdf.pdf
- Jeff Miller, "Earliest Uses of Symbols of Relation" (Harriot, Wallis, Bouguer): https://mathshistory.st-andrews.ac.uk/Miller/mathsym/relation/
- Encyclopedia of Mathematics, "Partially ordered set" (Leibniz, Cantor, Hausdorff): https://encyclopediaofmath.org/wiki/Partially_ordered_set
- MacTutor, "Eudoxus" y "Felix Hausdorff": https://mathshistory.st-andrews.ac.uk/Biographies/Eudoxus/ y https://mathshistory.st-andrews.ac.uk/Biographies/Hausdorff/
- Stanford Encyclopedia, "Peirce's Deductive Logic" (1870) y "Dedekind's Contributions to the Foundations of Mathematics": https://plato.stanford.edu/entries/peirce-logic/ y https://plato.stanford.edu/entries/dedekind-foundations/
