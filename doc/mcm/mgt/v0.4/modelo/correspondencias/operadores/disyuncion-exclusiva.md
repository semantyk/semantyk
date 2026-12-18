# MGT: disyunción exclusiva (⊕)

2026-12-16 · Dan · MGT v0.10

La disyunción exclusiva toma dos proposiciones y da la que es verdadera cuando exactamente una lo es. Fue la primera disyunción que se definió, aunque no como hoy: la estoica no dependía solo de los valores.

## 1. Definición original

| Quién | Cuándo | Obra | Qué declaró |
| --- | --- | --- | --- |
| Estoicos | s. III a. C. | Sexto Empírico, Diógenes Laercio VII | La disyunción es exclusiva y no veritativo-funcional: verdadera cuando necesariamente exactamente uno de los disyuntos lo es |
| Abelardo | s. XII | | Parece ser el primero en distinguir con claridad la exclusiva de la inclusiva (IEP) |
| Boole | 1847 y 1854 | *MAL*; *Laws of Thought* | x + y solo se interpreta si las clases "no abarcan individuos en común"; no es el ⊕ (sección 2) |
| Schröder, Daniell, Bernstein, Zhegalkin (Gégalkine) | Antes de Stone (fechas no verificadas) | | Conocían, en varias formas, la operación que Stone tomó como suma (Stone, 1938) |
| Stone | 1936 | "The theory of representations for Boolean algebras", *Trans. AMS* 40 | Las álgebras de Boole son exactamente los anillos booleanos con unidad; producto, la conjunción; suma, la diferencia simétrica |

> "one may take the logical product as ring product, and the operation of forming the 'symmetric difference' or 'complete disjunction' as ring addition" (Stone, 1938)
>
> Se puede tomar el producto lógico como producto del anillo, y la operación de formar la "diferencia simétrica" o "disyunción completa" como suma del anillo.

- **Definición vigente:** A ⊕ B es verdadera si una es verdadera y la otra no (IEP: "pero no las dos"). En clases es la diferencia simétrica, lo que está en A o en B pero no en las dos, que los topólogos llaman suma módulo 2 (Stone, 1938). La vigente es veritativo-funcional; la estoica pedía necesidad.
- **Signo:** no verificado quién introdujo ⊕ para esta conectiva.

## 2. Qué dice la definición y qué no

- **Dice:** exactamente una (estoicos, con necesidad; vigente, por valores); la suma de un anillo en que todo elemento cumple x² = x (Stone).
- **No dice:**
  - Que sea la suma de Boole. Stone (1938) dice que Boole no trataba 1 + x como término simple, así que su suma no era esta operación. Donde Boole sí la define, en clases sin elementos comunes, coincide con ⊕ y con ∨ (lectura nuestra).
  - Que x + x = 0, o que cada elemento sea su propio opuesto. Es un teorema del anillo, no parte de la definición (Encyclopedia of Mathematics; sistema.md, sección 11).

## 3. En el MGT

| Componente | Definición (fuente) | Lectura nuestra |
| --- | --- | --- |
| Foco | Lo que afirman A y B | El valor de verdad de cada una |
| Fin (¿qué pregunta responde?) | No lo declara | ¿Difieren? |
| Formas iniciales | Dos proposiciones; dos clases | Dos formas iniciales intercambiables |
| Isologías iniciales | La valuación de cada una | Conformar cada una con el foco |
| Transformador | La suma del anillo (Stone) | El operador |
| Transformación | Diferencia simétrica | Quitar lo compartido y quedarse con lo que distingue |
| Isología final | El igual del anillo | El igual |
| Forma final | A ⊕ B | Lo que separa a las dos formas |
| Isología de fin | No lo declara | Si al fin le basta saber que difieren |

**Encaje:** encaja con costo. Pierde un bit de dos, pero es la conectiva binaria que mejor se deja reformar: con una entrada guardada, la otra sale exacta.

## 4. Qué pierde y cómo se recupera

(V, F) y (F, V) dan V; (V, V) y (F, F) dan F. Con A guardada, B = A ⊕ (A ⊕ B).

| ¿Conserva o pierde? | Qué pierde | Cómo se recupera | Camino | Patrón |
| --- | --- | --- | --- | --- |
| Pierde | Cuál de las dos es la verdadera, o en qué valor coinciden | Guardar una entrada y volver a sumar: ⊕ es su propia inversa | Guardar antes, luego invertir | PR-10 |
| Pierde | La necesidad que pedían los estoicos | No sale de la tabla | Elegir con información de fuera | Nuevo (el mismo que en condicional.md) |
| Conserva el par | Si la salida va junto con una entrada, (A, B) → (A, A ⊕ B) no pierde nada | Aplicar otra vez la misma transformación | Invertir | Ninguno |

## 5. Dualidades

- **Las que declara la definición o sus axiomas:** ninguna en la estoica. En el anillo de Stone, 0 y 1 son el neutro de la suma y de la multiplicación.
- **Las que leemos nosotros:**
  - Con ⊕, x + x = 0: positivo y negativo coinciden, −x = x. La dualidad del signo desaparece (sistema.md, sección 11; Q7).
  - La suma restringida de Boole sería la forma compartida de ⊕ y ∨: Jevons la extendió en un sentido (unión) y el anillo en otro (diferencia simétrica). Sería una reconciliación en el sentido del MGT: dos formas que salen de una, cada una en su terreno (lectura nuestra, por medir).

## 6. Huecos

- **Del operador:** la veritativo-funcional no expresa la necesidad que la estoica pedía.
- **Del MGT que muestra:**
  - Una transformación que pierde y es su propia inversa: el MGT no distingue perder sin remedio de perder con remedio exacto si se guarda poco. Es Q15.
  - El neutro de ⊕ es F, y A ⊕ F = A: es la identidad de H2 (Q11), ahora en la lógica.
  - La desaparición del signo toca Q7.

## 7. Para conversar con Dan

1. ¿La suma de Boole, válida solo donde las clases no se tocan, cuenta como la forma que reconcilia a ∨ y ⊕?
2. En ⊕ cada forma es su propio opuesto (x + x = 0): ¿es un caso de la no-dualidad que buscas en Q7, o una pérdida del signo?

## Fuentes

- Stone, "The representation of Boolean algebras", *Bull. AMS* 44 (1938): https://www.ams.org/bull/1938-44-12/S0002-9904-1938-06871-1/S0002-9904-1938-06871-1.pdf
- Stone, "The theory of representations for Boolean algebras", *Trans. AMS* 40 (1936): https://www.ams.org/journals/tran/1936-040-01/S0002-9947-1936-1501865-8 (no lo leí; lo cita Stone en 1938)
- Encyclopedia of Mathematics, "Boolean ring": https://encyclopediaofmath.org/wiki/Boolean_ring
- Stanford Encyclopedia, "Ancient Logic": https://plato.stanford.edu/ENTRIES/logic-ancient/
- Stanford Encyclopedia, "George Boole": https://plato.stanford.edu/entries/boole/
- Internet Encyclopedia of Philosophy, "Propositional Logic": https://iep.utm.edu/propositional-logic-sentential-logic/
