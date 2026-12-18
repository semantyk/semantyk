# MGT: negación (¬)

2026-12-16 · Dan · MGT v0.10

La negación toma una proposición y da la que es verdadera cuando aquella no lo es. En la lógica clásica de dos valores es la única conectiva de una sola entrada que cambia el valor.

## 1. Definición original

| Quién | Cuándo | Obra | Qué declaró |
| --- | --- | --- | --- |
| Aristóteles | s. IV a. C. | *Metafísica* Γ.7, 1011b25 | Una negación es verdadera si dice de lo que no es que no es; afirmación y negación forman un par contradictorio |
| Estoicos | s. III a. C. | Sexto Empírico, *M* 8.103 y 8.89 | La negación es una partícula negativa antepuesta que gobierna toda la proposición; los contradictorios difieren solo por esa partícula |
| Boole | 1847 | *The Mathematical Analysis of Logic* | La clase no-X se escribe 1 − x |
| Frege | 1879 | *Begriffsschrift* | Un trazo vertical bajo el trazo de contenido expresa que el contenido no se da; es uno de sus dos operadores proposicionales primitivos, con el condicional |
| Heyting | 1930 | *Die formalen Regeln der intuitionistischen Logik* | ¬ entra como signo del sistema, en axiomas como ¬a → (a → b) |

> "the class not-X will be determined by the symbol 1-x" (Boole, 1847, citado en la Stanford Encyclopedia)
>
> La clase no-X quedará determinada por el símbolo 1 − x.

- **Definición vigente:** en la lógica clásica, ¬A es verdadera si y solo si A es falsa: la tabla de dos filas que Post (1921) y Wittgenstein (*Tractatus*, 1921) volvieron de uso común. En la intuicionista, ¬A equivale a A → ⊥: demostrar ¬A es dar una construcción que lleva cualquier demostración de A a una contradicción (interpretación BHK; Heyting 1930, "reducir p a una contradicción"). Brouwer la escribió después como A → 1 = 2. La intuicionista cambia el significado: ya no es un valor sino una construcción.
- **Signo:** ~ lo usó Peano en 1897; ¬ aparece por primera vez en Heyting (1930, p. 43).

## 2. Qué dice la definición y qué no

- **Dice:** cambia el valor de una sola proposición (clásica), o da una construcción que lleva A al absurdo (intuicionista).
- **No dice:**
  - Que ¬¬A sea A. Vale en la clásica, no en la intuicionista. Glivenko (1929) mostró que si p es demostrable en la clásica, ¬¬p lo es en la intuicionista.
  - Que A ∨ ¬A valga siempre. El intuicionismo lo niega (Brouwer).
  - Que ¬ sea "el afuera" de una distinción. Eso es lectura nuestra (sección 3).

## 3. En el MGT

| Componente | Definición (fuente) | Lectura nuestra |
| --- | --- | --- |
| Foco | Lo que la proposición afirma | El valor de verdad de A, la distinción verdadero o falso (sistema.md, sección 10) |
| Fin (¿qué pregunta responde?) | No lo declara | ¿No se da A? |
| Formas iniciales | Una proposición, A | Una forma inicial |
| Isologías iniciales | La valuación de A (definición vigente) | Conformar: asignar a A su valor en el foco |
| Transformador | La partícula o el trazo de negación | El operador |
| Transformación | Antepone la partícula (estoicos); 1 − x (Boole) | Tomar el afuera de la distinción que A sostiene |
| Isología final | En Boole, el signo igual de y = 1 − x | El igual |
| Forma final | ¬A | Una forma nueva sobre el mismo foco |
| Isología de fin | No lo declara | Si ¬A responde a lo que el fin pregunta |

**Encaje:** encaja en la clásica: es la transformación más limpia del catálogo, una de una entrada que no pierde. Encaja con costo en la intuicionista, donde reformar ya no devuelve la forma inicial.

## 4. Qué pierde y cómo se recupera

| ¿Conserva o pierde? | Qué pierde | Cómo se recupera | Camino | Patrón |
| --- | --- | --- | --- | --- |
| Conserva (clásica) | Nada: V → F y F → V, cada salida tiene una sola entrada | Negar otra vez | Invertir | Ninguno |
| Pierde (intuicionista) | La construcción de A: de una demostración de ¬¬A no sale una demostración de A | No desde ¬¬A; hay que volver a la demostración de A | Guardar antes lo que se pierde | Nuevo |

## 5. Dualidades

- **Las que declara la definición o sus axiomas:** afirmación y negación como par contradictorio (Aristóteles); los contradictorios estoicos; x y 1 − x en Boole, que no comparten elementos.
- **Las que leemos nosotros:** adentro y afuera de una distinción, que el MGT dice que co-surgen al enfocar (lectura nuestra). La negación clásica sería pasar de uno a otro sin tocar la frontera; la intuicionista no admite que la frontera quede siempre trazada.

## 6. Huecos

- **Del operador:** la clásica no distingue entre que A sea falsa y que A no se pueda construir; esa distinción la introduce Brouwer (1907) y la formaliza Heyting (1930).
- **Del MGT que muestra:**
  - El MGT no nombra la operación de tomar el afuera de una distinción, aunque dice que el afuera co-surge al enfocar: por nombrar.
  - Reformar que no devuelve la forma, aun siendo de una sola entrada: toca Q15 (cuánto se pierde y en qué dirección).
  - El ¬A intuicionista se define por la contradicción, el cero de la lógica (resumen.md, patrón 6): toca Q16.

## 7. Para conversar con Dan

1. ¿El afuera que co-surge al enfocar es la negación clásica, o algo que el MGT quiere distinto de ella?
2. ¿Cuál negación toma el MGT por defecto: la que siempre devuelve la forma (clásica) o la que la pierde (intuicionista)?

## Fuentes

- Primarias: Frege, *Begriffsschrift* (1879), facsímil en la Universidad de Göttingen: https://gdz.sub.uni-goettingen.de/download/pdf/PPN538957069/PPN538957069.pdf (no pude leer el texto; las citas de Frege vienen de la Stanford Encyclopedia).
- Stanford Encyclopedia, "George Boole": https://plato.stanford.edu/entries/boole/
- Stanford Encyclopedia, "Ancient Logic": https://plato.stanford.edu/ENTRIES/logic-ancient/
- Stanford Encyclopedia, "Frege's Logic": https://plato.stanford.edu/entries/frege-logic/
- Stanford Encyclopedia, "Intuitionism in the Philosophy of Mathematics" y "The Development of Intuitionistic Logic": https://plato.stanford.edu/entries/intuitionism/ y https://plato.stanford.edu/entries/intuitionistic-logic-development/
- Jeff Miller, "Earliest Uses of Symbols of Set Theory and Logic": https://mathshistory.st-andrews.ac.uk/Miller/mathsym/set/
- Internet Encyclopedia of Philosophy, "Propositional Logic" (Post y Wittgenstein): https://iep.utm.edu/propositional-logic-sentential-logic/
