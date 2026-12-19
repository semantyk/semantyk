# Problema E11 — Dos esquemas de clasificación del mismo dominio

Un mismo conjunto de 5645 objetos fue clasificado de forma independiente con dos esquemas distintos, A y B,
que cubren el mismo dominio. Cada esquema asigna a cada objeto **exactamente una** categoría.

- `esquema_A.csv`: las 12 categorías de A (`codigo,nombre`).
- `esquema_B.csv`: las 15 categorías de B (`codigo,nombre`).
- `objetos.csv`: una fila por objeto (`id,cat_A,cat_B`), con la categoría que le asignó cada esquema.

Los nombres son inventados y no informan nada. Las etiquetas tienen errores: en cada esquema, una fracción
desconocida de las etiquetas (no necesariamente igual en A y en B) se reemplazó por una categoría de ese
mismo esquema elegida al azar, sin relación con el objeto ni con la otra etiqueta. Algunas categorías son
mucho más frecuentes que otras.

## Tarea

Para cada par (categoría de A, categoría de B), di qué relación hay entre lo que **realmente** abarcan las dos
categorías (es decir, sin los errores de etiquetado), con una de estas cinco etiquetas, siempre leída
como "la categoría de A es … que la de B":

| etiqueta | significado |
| --- | --- |
| `equivalente` | abarcan exactamente lo mismo |
| `mas_amplia` | la de A contiene por completo a la de B y abarca algo más |
| `mas_estrecha` | la de A está contenida por completo en la de B, que abarca algo más |
| `solapada` | comparten una parte, y cada una tiene una parte que la otra no tiene |
| `disjunta` | no comparten nada |

## Respuesta

Un archivo CSV (UTF-8) con encabezado `a,b,relacion` y una fila por par. Los pares que no aparezcan se
toman como `disjunta`, así que basta con listar los pares no disjuntos (listar también los disjuntos es
válido). Cada par puede aparecer una sola vez; los códigos deben existir en los esquemas.

Ejemplo de forma (valores inventados):

```
a,b,relacion
A03,B07,equivalente
A05,B02,mas_amplia
A05,B11,solapada
```

## Calificación

- Se cuentan como positivos los pares cuya relación (verdadera o declarada) no es `disjunta`. Un par
  declarado es acierto solo si su etiqueta coincide exactamente con la verdadera.
  Precisión = aciertos / pares declarados no disjuntos; exhaustividad = aciertos / pares verdaderos no
  disjuntos; F1 = media armónica.
- q = F1 (entre 0 y 1).
- Envía con `e2-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo indica si el formato
  es válido (no informa del F1). Cuenta el **último** envío válido.
