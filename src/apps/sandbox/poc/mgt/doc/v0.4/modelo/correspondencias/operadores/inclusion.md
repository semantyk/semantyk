# MGT: inclusión (⊆)

2026-12-16 · Dan · MGT v0.10

A ⊆ B dice que todo elemento de A es elemento de B. Es una relación entre dos clases, no una operación, y hoy se define con la pertenencia.

## 1. Definición original

| Quién | Cuándo | Obra | Qué declaró |
| --- | --- | --- | --- |
| Gergonne | 1816–1817 | *Annales de mathématiques pures et appliquées* 7, pp. 189–228 (título del artículo no verificado) | La letra C para *contient*, y su conversa (Miller, citando a Paul Taylor y a Quine) |
| Peirce | 1880 | "On the Algebra of Logic" | Toma la subsunción, y no la igualdad, como relación primitiva |
| Schröder | 1890 | *Vorlesungen über die Algebra der Logik*, vol. 1 | Signos para "subordinado" y "supraordinado"; antes se usaban < y > (Cajori, citado por Miller) |
| Dedekind | 1888 | *Was sind und was sollen die Zahlen?*, §3 y §6 | A es parte (Teil) de S "cuando todo elemento de A es también elemento de S"; parte propia, si además es distinta de S |
| Peano | 1889 | *Arithmetices principia*, sección IV | a Ɔ b: "la clase a está contenida en la clase b"; el mismo signo se lee "deducitur" entre proposiciones |

> "A system A is said to be part of a system S when every element of A is also element of S." (Dedekind, §3, traducción de Beman, 1901)
>
> Se dice que un sistema A es parte de un sistema S cuando todo elemento de A es también elemento de S.

- **Definición vigente:** A ⊆ B si y solo si para todo x, x ∈ A implica x ∈ B. Coincide con Dedekind y con la fórmula 50 de Peano. Lo que cambió es el estatus: Peirce y Schröder la tomaban como primitiva; en Zermelo (Untermenge) se define con ∈.
- **Signo:** C de Gergonne (1816–1817); el signo de Schröder (1890); Ɔ de Peano (1889); el signo de Dedekind, que el escaneo de Beman aproxima con un "3". Quién introdujo ⊆ con la raya, y por qué ⊂ significa unas veces inclusión y otras inclusión propia: **no verificado**.

## 2. Qué dice la definición y qué no

- **Dice:** todo elemento de A está en B. La parte de Dedekind incluye a S mismo; la parte propia es otra definición (§6). Peano declara que dos clases son iguales cuando cada una está contenida en la otra (fórmula 51); Zermelo lo vuelve axioma (Axioma I).
- **No dice:** cuánto de B ocupa A ni cuáles elementos le faltan. Que la inclusión sea un orden parcial se demuestra; Russell (1903) señala que es transitiva y que ∈ no lo es.

## 3. En el MGT

| Componente | Definición (fuente) | Lectura nuestra |
| --- | --- | --- |
| Foco | Los elementos de A | Lo que está dentro de la forma menor |
| Fin (¿qué pregunta responde?) | ¿Todo A es B? | ¿Esta forma vale dentro de la frontera de aquella? |
| Formas iniciales | A y B | Dos formas sobre el mismo universo |
| Isologías iniciales | x ∈ A, x ∈ B | Qué es cada elemento en cada forma |
| Transformador | No hay | No hay |
| Transformación | No hay: es una relación | Ninguna; isología sin transformador (HF-5) |
| Isología final | A ⊆ B, verdadero o falso | Una isología en un solo sentido: de A a B se conserva, de B a A no |
| Forma final | No hay | No hay |
| Isología de fin | No aplica | No aplica |

**Encaje:** encaja con costo. La inclusión es media isología: A ⊆ B y B ⊆ A dan A = B (Peano, fórmula 51), la isología total. El MGT no tiene nombre para una isología que vale en un solo sentido. En Peano, el mismo signo es contener entre clases y deducir entre proposiciones; leer eso como "frontera" o como "confinar" es nuestro.

## 4. Qué pierde y cómo se recupera

| ¿Conserva o pierde? | Qué pierde | Cómo se recupera | Camino | Patrón |
| --- | --- | --- | --- | --- |
| Pierde | Lo que sobra en B: {1} ⊆ {1, 2} y {1} ⊆ {1, 7} afirman lo mismo de A | Guardar B − A | Guardar antes | PR-10 |
| Pierde | El tamaño de la diferencia: A ⊆ B no dice si A es casi B o casi nada de B | Medir aparte: el cardinal de B − A, que a su vez pierde el resto (PR-11) | Elegir entre candidatas | PR-11 |
| Conserva | Si vale en los dos sentidos, nada: A = B | Invertir: la inclusión de vuelta | Invertir | Nuevo: la isología como dos inclusiones |

## 5. Dualidades

- **Las que declara la definición o sus axiomas:** contener y estar contenido, los dos signos conversos de Gergonne y de Schröder; parte y parte propia en Dedekind.
- **Las que leemos nosotros:** dentro de la frontera y fuera de ella; contener y deducir como una sola relación leída en clases y en proposiciones.

## 6. Huecos

- **Del operador:** no compara clases que no se contienen: {1, 2} y {2, 3} no están en ningún sentido, así que el orden es parcial. Tampoco hay una clase que contenga a todas (conjuntos.md, sección 4).
- **Del MGT que muestra:** cómo se escribe una isología de un solo sentido, por nombrar; para qué formas vale una isología, porque A ⊆ B es un "para todo x" (H5, Q12); dentro de qué universo se compara (H14).

## 7. Para conversar con Dan

1. Si A ⊆ B y B ⊆ A dan A = B, ¿la isología del MGT es siempre de ida y vuelta, o una inclusión ya es isología?
2. Peano usa el mismo signo para "está contenida" y para "se deduce". ¿En el MGT son la misma frontera?

## Fuentes

- Dedekind, trad. Beman, 1901, §§3 y 6: https://www.gutenberg.org/files/21016/21016-pdf.pdf
- Peano, *Arithmetices principia*, 1889, sección IV, fórmulas 50 y 51: https://archive.org/details/arithmeticespri00peangoog
- Stanford Encyclopedia of Philosophy, "The Algebra of Logic Tradition" (Peirce, 1880; Schröder): https://plato.stanford.edu/entries/algebra-logic-tradition/
- Russell, *The Principles of Mathematics*, 1903, §21: https://fair-use.org/bertrand-russell/the-principles-of-mathematics/s21
- Zermelo, 1908, Axioma I, citado en Wikipedia alemana, "Zermelo-Mengenlehre": https://de.wikipedia.org/wiki/Zermelo-Mengenlehre
- Miller, "Earliest Uses of Symbols of Set Theory and Logic" (Gergonne, Schröder, Cajori): https://mathshistory.st-andrews.ac.uk/Miller/mathsym/set/
