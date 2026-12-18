# MGT: derivabilidad (⊢, Γ ⊢ φ)

2026-12-16 · Dan · MGT v0.10

Γ ⊢ φ dice que φ se puede derivar de las premisas Γ con las reglas de un sistema. No es una conectiva: no da una proposición nueva, sino que habla de proposiciones desde fuera del lenguaje. El signo viene de Frege, pero Frege no le dio este significado.

## 1. Definición original

| Quién | Cuándo | Obra | Qué declaró |
| --- | --- | --- | --- |
| Frege | 1879 | *Begriffsschrift* | El trazo horizontal (de contenido) junta lo que sigue en un contenido juzgable; el trazo vertical (de juicio) lo afirma. Sin él, la expresión es "una mera combinación de ideas" que no se afirma. Usa un solo modo de inferencia, más sustitución |
| Whitehead y Russell | 1910 | *Principia Mathematica* | ⊢, "el signo de aserción", significa que lo que sigue se afirma |
| Herbrand | 1930 | Tesis, cap. 3 | La derivabilidad de P desde H equivale a que H ⊃ P sea demostrable (teorema de la deducción; Tarski dijo tenerlo desde 1921) |
| Gentzen | 1934–1935 | Tesis doctoral | Un secuente es una lista Γ de fórmulas, una flecha y una conclusión; luego, una lista de casos tras la flecha |

> "The sign ⊢, called the "assertion-sign," means that what follows is asserted." (*Principia*, 1910, introducción; el signo se perdió en la copia que leí)
>
> El signo ⊢, llamado "signo de aserción", significa que lo que sigue se afirma.

- **Definición vigente:** Γ ⊢ φ si hay una derivación de φ a partir de Γ en un sistema dado. El trazo simple se reserva para la derivabilidad y el doble (⊨) para la consecuencia semántica (Franks). El cambio va de afirmar un contenido (Frege, *Principia*) a una relación entre premisas y conclusión. Quine (1951) mantuvo el signo porque el sentido de Frege, "algo oscuro", estaba "bastante cerca" de la derivabilidad formal. Béziau señala que el significado moderno es "muy distinto" del de Frege. Quién escribió primero Γ ⊢ φ como relación: no verificado.
- **Signo:** Frege (1879). En los secuentes, ⊢ sustituye a la flecha original de Gentzen.

## 2. Qué dice la definición y qué no

- **Dice:** Frege, que un contenido se afirma; la vigente, que existe una derivación con las reglas de un sistema.
- **No dice:**
  - Que lo derivable sea verdadero en todo modelo. Eso es ⊨, y que coincidan en primer orden es un teorema: todo lo válido es demostrable (Gödel, tesis de 1929, publicada en 1930).
  - Cuál derivación ni cuántas hay. Solo dice que hay al menos una.
  - Que haya un procedimiento para decidirlo. Para la validez de primer orden no lo hay (Church y Turing, 1936, según sistema.md; no lo verifiqué aquí).

## 3. En el MGT

| Componente | Definición (fuente) | Lectura nuestra |
| --- | --- | --- |
| Foco | Las fórmulas del sistema | Lo que hablan premisas y conclusión |
| Fin (¿qué pregunta responde?) | No lo declara | ¿Se puede llegar de Γ a φ con estas reglas? |
| Formas iniciales | Las premisas Γ (y los axiomas) | Las formas iniciales de una cadena |
| Isologías iniciales | Que cada premisa sea una fórmula bien formada | Conformar cada premisa |
| Transformador | Las reglas de inferencia (modus ponens, sustitución) | El transformador de cada eslabón |
| Transformación | Aplicar reglas, paso por paso | Una cadena de MGT (MGT.md, Cadena) |
| Isología final | Que la última línea sea φ | El igual al final de la cadena |
| Forma final | φ | La forma final de la cadena |
| Isología de fin | No lo declara | ⊢ mismo: afirma que la cadena existe, sin mostrarla |

**Encaje:** encaja con costo. La vigente encaja como afirmación sobre una cadena: no es un MGT sino lo que se dice de uno. La de Frege no encaja como transformación: afirmar un contenido es un acto sobre una sola forma que el MGT no tiene.

## 4. Qué pierde y cómo se recupera

Muchas derivaciones, y muchos Γ, dan el mismo Γ ⊢ φ.

| ¿Conserva o pierde? | Qué pierde | Cómo se recupera | Camino | Patrón |
| --- | --- | --- | --- | --- |
| Pierde | Cuál derivación fue: el camino | Guardar la demostración como objeto | Guardar antes | PR-13 (el camino), en otro sistema |
| Pierde | Qué premisas se usaron de verdad | Volver a la derivación | Guardar antes | PR-10 |
| Conserva la ida y la vuelta entre niveles | Nada: Γ, A ⊢ B si y solo si Γ ⊢ A → B (Herbrand, 1930) | El propio teorema | Invertir | Ninguno |

## 5. Dualidades

- **Las que declara la definición o sus axiomas:** afirmado y no afirmado (Frege: el trazo de juicio contra la "mera combinación de ideas"); antecedente y sucedente del secuente (Gentzen).
- **Las que leemos nosotros:** ⊢ y ⊨, derivar y valer, como dos caminos al mismo sitio que Gödel mostró que coinciden en primer orden (sistema.md, sección 11). Y → dentro del lenguaje frente a ⊢ fuera, ligados por el teorema de la deducción (lectura nuestra).

## 6. Huecos

- **Del operador:** ⊢ no muestra la derivación; en sistemas como la aritmética hay verdades sin derivación (Gödel, 1931, según sistema.md).
- **Del MGT que muestra:**
  - El MGT no tiene el acto de afirmar una forma, el trazo de Frege. Toca H12 (Q17): qué hace verdadera una forma.
  - Decir que una cadena existe sin escribirla toca H6 (Q13).
  - Lo que se pierde es el camino: H7 (Q14).
  - El teorema de la deducción mueve una relación de fuera a una conectiva de dentro: toca Q8 y el patrón 8 de resumen.md.

## 7. Para conversar con Dan

1. ¿El MGT necesita un acto de afirmar una forma, como el trazo de juicio de Frege, distinto de las isologías?
2. Γ ⊢ φ dice que la cadena existe sin mostrarla: ¿eso es un MGT, o lo que se dice de un MGT?

## Fuentes

- Stanford Encyclopedia, "Frege's Logic": https://plato.stanford.edu/entries/frege-logic/
- Primarias: Frege, *Begriffsschrift* (1879): https://gdz.sub.uni-goettingen.de/download/pdf/PPN538957069/PPN538957069.pdf (no pude leer el texto); *Principia Mathematica*, vol. I (1910): https://gutenberg.org/cache/epub/78050/pg78050-images.html
- Franks, sobre el teorema de la deducción y el origen del signo: https://www3.nd.edu/~cfranks/dt.pdf
- Stanford Encyclopedia, "The Development of Proof Theory" (Gentzen; Hilbert y Ackermann, 1928): https://plato.stanford.edu/entries/proof-theory-development/
- Stanford Encyclopedia, "Kurt Gödel": https://plato.stanford.edu/entries/goedel
- Béziau, "The Adventures of the Turnstile": https://cs.nyu.edu/pipermail/fom/2017-January/020236.html y https://www.uni-log.org/ULS6-turnstile.html
