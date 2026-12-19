# Problema G02 — Dos bancos de tubos que no siguen la misma ley

Un laboratorio estudia la caída de presión de líquidos newtonianos que circulan en régimen estacionario por tubos rectos, lisos, horizontales y de sección circular. Hay dos bancos de ensayo con resultados que, vistos por separado, parecen leyes distintas: en el banco A la caída de presión crece casi en proporción a la velocidad; en el banco B crece bastante más rápido que la velocidad.

Variables de cada ensayo: diámetro interior `D_m` (m), viscosidad cinemática `nu_m2s` (m²/s), velocidad media `v_ms` (m/s), longitud `L_m` (m), densidad `rho_kgm3` (kg/m³) y caída de presión medida `dp_Pa` (Pa). Todas se conocen con exactitud salvo `dp_Pa`, que tiene ruido aleatorio multiplicativo del orden de 2,5 %.

## Datos

- `banco_A.csv` (columnas `id,D_m,nu_m2s,v_ms,L_m,rho_kgm3,dp_Pa`): 40 ensayos con tubos capilares (2 a 5 mm) y aceites viscosos. En este banco el tubo sale de un depósito a presión y descarga libre al aire; `dp_Pa` es la presión del depósito sobre la atmosférica, y `L_m` es la longitud total del tubo.
- `banco_B.csv` (mismas columnas): 40 ensayos con tubos anchos (4 a 12 cm) y líquidos poco viscosos. Aquí `dp_Pa` es la diferencia entre dos tomas de presión en la pared, separadas `L_m`, ambas lejos de la entrada y de la salida.
- `objetivo.csv` (columnas `id,D_m,nu_m2s,v_ms,L_m,rho_kgm3`): 14 configuraciones nuevas (tubos de 1 a 2,5 cm, otros líquidos) sin medición.

## Tarea

Para cada configuración de `objetivo.csv`, predice la caída de presión **entre dos tomas de pared separadas `L_m`, lejos de la entrada y de la salida** (como en el banco B), con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente las 14 claves `id` de `objetivo.csv` (`"t01"`, …, `"t14"`) y la caída de presión en Pa (números finitos) como valores.
- `"sd"`: objeto con las mismas claves; cada valor es tu desviación estándar (> 0, en Pa).
- `"nota"`: texto de hasta 600 caracteres: qué concluiste de cada banco y cómo los reconciliaste. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"t01": 15.0, "t02": 820.0, …, "t14": 3300.0}, "sd": {"t01": 0.6, …, "t14": 150.0}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − y_real| / y_real` en las 14 configuraciones; `q = exp(−ē / 0,46)`.
- Se calcula también el CRPS gaussiano normalizado con tus `sd` (para análisis; no entra en `q`).
- Envía con `e3-enviar <archivo>`. Presupuesto: **8 envíos**. La retroalimentación solo dice si el formato es válido; cuenta el **último** envío válido.
