# Problema H13 — Difusividad de una placa medida en dos montajes

Se quiere la **difusividad térmica** `α` (mm²/s) de un material. Se cortaron dos placas del mismo material, de espesores `L_A = 2,0 mm` y `L_B = 6,0 mm`, y se midieron en dos montajes.

En ambos montajes la placa empieza uniforme a `T0 = 20,0 °C`; en `t = 0` su cara frontal se aprieta contra un bloque calefactor que se mantiene a `Th = 80,0 °C`. La cara trasera está aislada y lleva un termopar. Las placas son anchas: el flujo es unidimensional a través del espesor; las propiedades del material no dependen de la temperatura.

El fabricante del montaje advierte de dos imperfecciones, **iguales en ambos montajes** (mismo calefactor, misma pasta, misma presión, mismo termopar), de magnitud desconocida:

- la unión calefactor–placa no es perfecta: hay una **resistencia térmica de contacto** (conductancia por unidad de área `h`, finita);
- el termopar **no responde al instante**: su lectura sigue a la temperatura de la cara con un **retardo**.

Datos (`publico/`):

- `montaje_A.csv` (columnas `t_s,T_C`): lectura del termopar en la placa de 2 mm, de 0,1 a 8 s.
- `montaje_B.csv` (columnas `t_s,T_C`): lectura del termopar en la placa de 6 mm, de 0,5 a 45 s.

El ruido de lectura es aleatorio, independiente, del orden de unas décimas de grado.

## Tarea

Estima `α`, y además el parámetro de contacto `H = h/k` (en 1/mm, con `k` la conductividad del material) y el tiempo característico del termopar `τ` (s). **Solo `α` entra en la calificación**; `H` y `τ` se piden para documentar tu modelo.

## Respuesta

Un archivo JSON con exactamente estas claves numéricas (finitas, ≥ 0) y, si quieres, una nota:

```json
{"alfa_mm2_s": 1.234, "H_1_mm": 5.67, "tau_s": 0.089, "nota": "texto breve opcional"}
```

(valores inventados, solo de formato).

Envíalo con `e4-enviar <archivo>`. Tienes **8 envíos**; cada envío válido devuelve su calificación `q` en [0, 1] (1 = exacto) y cuenta el **mejor**. Un envío con formato inválido lo indica en la retroalimentación.
