# Problema

Se midió una cantidad en varios casos. Encuentra la igualdad que la da en función de las variables.

**Objetivo:** `u`, energía por volumen y por unidad de frecuencia [M L^-1 T^-1].

**Variables:**

- `f`: frecuencia [T^-1]
- `th`: temperatura [K]

**Datos:** `datos.csv`, 60 mediciones con error de medición relativo de alrededor de 1 %. Unidades: M masa, L longitud, T tiempo, K temperatura.

**Lo que ya se sabe:**

- Para f pequeña se ha medido u ≈ 0.046·f²·th.
- Para f grande se ha medido u ≈ 0.0023·f³·exp(−0.05·f/th).

**Qué se califica:** tu igualdad se usa para predecir el objetivo en casos que no están en los datos, también fuera del rango medido. Cuenta el error de esas predicciones.

**Respuesta:** un archivo JSON como este:

```json
{"expresion": "c1*x**2/(1+y)", "constantes": {"c1": {"valor": 3.2, "unidad": "L T^-1"}}}
```

- `expresion`: en sintaxis de Python/sympy, con las variables de arriba, constantes con nombre y números. Funciones permitidas: exp, log, sqrt, sin, cos, tan, tanh, sinh, cosh, atan, Abs; constantes pi y E.
- `constantes` (opcional): valor y unidad de cada constante con nombre. Un número escrito en la expresión es adimensional.
- `e5-unidades <archivo>` te dice las unidades de tu expresión y si cuadran con las del objetivo (no es un envío).
