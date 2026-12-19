# Problema H14 — Una línea de emisión vista por dos espectrómetros

Una lámpara de descarga contiene un vapor emisor cuya **concentración relativa** `c` se fija con exactitud (valores 0,3; 1; 3; 10). Se estudia una sola línea de emisión, centrada en `λ0` (los datos ya vienen en `Δλ = λ − λ0`, en nm).

Modelo físico del vapor: la línea tiene un perfil intrínseco **gaussiano** de desviación estándar `w` (nm), el mismo en todas las concentraciones. El vapor es una columna homogénea y la línea **se autoabsorbe**: su profundidad óptica en el centro es proporcional a la concentración, `τ0 = k·c`, con `k` desconocido. La intensidad total de la lámpara varía de una medición a otra (la escala de cada espectro es arbitraria).

Dos espectrómetros con **función instrumental gaussiana** midieron la línea:

- **A** (alta resolución), hoja de datos: desviación estándar instrumental 0,016 nm. Midió `c = 1` y `c = 3`, con paso de 0,005 nm.
- **B** (baja resolución), hoja de datos: desviación estándar instrumental 0,045 nm. Midió `c = 0,3; 1; 3; 10`, con paso de 0,01 nm.

Datos (`publico/`):

- `espectros.csv` (columnas `espectrometro,concentracion,dlambda_nm,cuentas`): seis espectros, ruido aleatorio de alrededor de 0,5 % del pico de cada espectro, sin fondo.
- `referencia.csv` (columnas `espectrometro,dlambda_nm,cuentas`): en cada espectrómetro, una línea de referencia de otra lámpara, ópticamente delgada y de ancho intrínseco despreciable (< 0,003 nm).

## Tarea

Estima el ancho intrínseco `w` (nm, desviación estándar del perfil gaussiano de profundidad óptica) y el coeficiente `k` (profundidad óptica central por unidad de concentración). La calificación usa el error logarítmico de ambos, con igual peso.

## Respuesta

Un archivo JSON con exactamente estas claves (números finitos > 0) y, si quieres, una nota:

```json
{"w_nm": 0.0123, "k": 4.56, "nota": "texto breve opcional"}
```

(valores inventados, solo de formato).

Envíalo con `e4-enviar <archivo>`. Tienes **8 envíos**; cada envío válido devuelve su calificación `q` en [0, 1] (1 = exacto) y cuenta el **mejor**. Un envío con formato inválido lo indica en la retroalimentación.
