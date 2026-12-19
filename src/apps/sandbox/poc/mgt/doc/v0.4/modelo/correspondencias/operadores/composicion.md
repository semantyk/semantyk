# MGT: composición de funciones (g ∘ f)

2026-12-16 · Dan · MGT v0.10

Componer es hacer de dos transformaciones una sola: si φ lleva S a φ(S) y ψ está definida sobre φ(S), la compuesta lleva cada s a ψ(φ(s)).

## 1. Definición original

| Quién | Cuándo | Obra | Qué declaró |
| --- | --- | --- | --- |
| Euler | 1748 | *Introductio in analysin infinitorum* | La función como "expresión analítica compuesta de cualquier manera" de la variable y constantes. Es composición de expresiones, no de funciones |
| Cayley | 1854 | "On the theory of groups, as depending on the symbolic equation θⁿ = 1" | Símbolos de operación que se multiplican, "no en general conmutativos, pero asociativos" |
| Dedekind | 1888 | *Was sind und was sollen die Zahlen?*, §21 y §25 | La Abbildung φ de S es una ley; si ψ es Abbildung de φ(S), la compuesta θ cumple θ(s) = ψ(φ(s)) y se escribe ψφ |

> "the order of the symbols φ, ψ is to be considered, since in general the symbol φψ has no interpretation" (Dedekind, §25, traducción de Beman, 1901)
>
> Hay que atender al orden de los símbolos φ, ψ, porque en general el símbolo φψ no tiene interpretación.

- **Definición vigente:** (g ∘ f)(x) = g(f(x)), con f: A → B y g: B → C. Coincide con Dedekind en el orden: se escribe a la izquierda lo que se aplica después. Difiere en qué es una función: para Dedekind es una ley; hoy es un conjunto de pares. No verifiqué quién hizo ese cambio.
- **Signo:** Dedekind escribe ψφ, por yuxtaposición. El círculo ∘ aparece en Bourbaki (1944 y 1949) según una búsqueda publicada en Math Stack Exchange (2012), que no encontró usos anteriores; no está en Cajori ni en Miller. **No verificado** en una fuente de referencia. También se usa la notación a la derecha, (xf)g, en la que fg es "primero f".
- **Orden de lectura:** g ∘ f se lee "g después de f": primero f. Dedekind ya lo fija así en 1888 con ψφ. Que alguien lo haya fijado para todos: **no verificado**; las dos convenciones siguen vivas.

## 2. Qué dice la definición y qué no

- **Dice:** la compuesta existe solo si la segunda está definida donde cae la primera (ψ sobre φ(S)); el orden importa; agrupar tres da lo mismo (Dedekind, §25; Cayley, 1854); existe la transformación idéntica (Dedekind, §21).
- **No dice:** que la compuesta de dos inyectivas sea inyectiva, ni cuándo se puede deshacer; son teoremas posteriores. Tampoco dice nada del valor intermedio φ(s): la compuesta no lo guarda.

## 3. En el MGT

| Componente | Definición (fuente) | Lectura nuestra |
| --- | --- | --- |
| Foco | Los elementos s de S (Dedekind) | Lo que viaja por la cadena sin perderse |
| Fin (¿qué pregunta responde?) | No lo declara | ¿Qué sale de aplicar una transformación tras otra? |
| Formas iniciales | φ y ψ, dos transformaciones | Dos transformaciones tratadas como formas (Q8) |
| Isologías iniciales | ψ está definida sobre φ(S) | Que la salida de una sea entrada de la otra: el eslabón de la cadena |
| Transformador | No lo nombra | El acto de componer |
| Transformación | Formar θ con θ(s) = ψ(φ(s)) | Cadena del MGT, escrita como una sola transformación |
| Isología final | θ(s) = ψ(φ(s)) para todo s | El igual entre la cadena y su resumen |
| Forma final | θ = ψφ | Una transformación nueva |
| Isología de fin | No aplica | No aplica |

**Encaje:** encaja con costo. La composición es la cadena del MGT, pero sus formas son transformaciones, y el MGT aún no dice dónde va el transformador cuando es forma (Q8).

## 4. Qué pierde y cómo se recupera

| ¿Conserva o pierde? | Qué pierde | Cómo se recupera | Camino | Patrón |
| --- | --- | --- | --- | --- |
| Pierde | Los factores: θ(x) = 2x + 2 sale de f(x) = x + 1 y g(y) = 2y, y también de f(x) = 2x y g(y) = y + 2 | Tomar todas las factorizaciones y elegir con un dato de fuera | Elegir entre candidatas | PR-10 |
| Pierde | El valor intermedio φ(s) | Guardarlo junto con la salida | Guardar antes | Nuevo: el camino interno de una cadena (cercano a PR-13) |
| Pierde o conserva | Sobre los elementos, conserva si las dos son inyectivas | Invertir: (g ∘ f)⁻¹ = f⁻¹ ∘ g⁻¹, en orden contrario (teorema, no definición) | Invertir | Nuevo: reformar invierte el orden |

## 5. Dualidades

- **Las que declara la definición o sus axiomas:** ninguna. Dedekind y Cayley declaran que el orden importa: φψ no es ψφ.
- **Las que leemos nosotros:** componer y descomponer como agregar y desagregar del glosario; ir y volver por la cadena como transformar y reformar, con el orden invertido al volver.

## 6. Huecos

- **Del operador:** no está definida si las fronteras no coinciden (Dedekind: "φψ has no interpretation"); no decide en qué factores se descompone una transformación.
- **Del MGT que muestra:** dónde va el transformador cuando la transformación es forma (H3, Q8); el orden de los pasos y el valor intermedio que se pierde (H7, Q14); que reformar una cadena recorre los eslabones al revés, por nombrar.

## 7. Para conversar con Dan

1. En g ∘ f, ¿las formas iniciales son f y g, o es x, con f y g como dos transformadores en cadena?
2. Si el MGT se lee del fondo al fin, ¿la cadena se escribe en el orden en que se aplica (f; g) o en el de la composición (g ∘ f)?
3. ¿El valor intermedio que la compuesta no guarda es una forma que vuelve al fondo?

## Fuentes

- Dedekind, *Essays on the Theory of Numbers*, trad. Beman, 1901, §§2, 21, 25: https://www.gutenberg.org/files/21016/21016-pdf.pdf
- Euler, 1748, citado en MacTutor, "The function concept": https://mathshistory.st-andrews.ac.uk/HistTopics/Functions/
- Cayley, 1854, citado en Groupprops, "Historical definitions of group": https://groupprops.subwiki.org/wiki/Historical_definitions_of_group
- Miller, "Earliest Uses of Function Symbols" (sin entrada para ∘): https://mathshistory.st-andrews.ac.uk/Miller/mathsym/functions
- Wikipedia, "Function composition" (orden y notación a la derecha): https://en.wikipedia.org/wiki/Composition_of_functions
- Respuesta de Math Stack Exchange (2012) sobre Bourbaki y ∘, reenviada en: https://mail-archive.com/chat@forums.jsoftware.com/msg03841.html (fuente secundaria)
