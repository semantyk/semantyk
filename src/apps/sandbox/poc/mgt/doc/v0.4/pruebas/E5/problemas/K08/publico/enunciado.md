# Problema

Se midió una cantidad en varios casos. Encuentra la igualdad que la da en función de las variables.

**Objetivo:** `C`, energía que hay que dar por grado, por unidad de cantidad [M L^2 T^-2 K^-1].

**Variables:**

- `T`: temperatura [K]

**Datos:** `datos.csv`, 60 mediciones con error de medición relativo de alrededor de 1 %. Unidades: M masa, L longitud, T tiempo, K temperatura.

**Lo que ya se sabe:**

- A temperatura alta se ha medido C ≈ 24.9.
- A temperatura baja se ha medido C ≈ 24.9·(310/T)²·exp(−310/T).

**Qué se califica:** tu igualdad se usa para predecir el objetivo en casos que no están en los datos, también fuera del rango medido. Cuenta el error de esas predicciones.

**Respuesta:** un archivo JSON como este:

```json
{"expresion": "c1*x**2/(1+y)", "constantes": {"c1": {"valor": 3.2, "unidad": "L T^-1"}}}
```

- `expresion`: en sintaxis de Python/sympy, con las variables de arriba, constantes con nombre y números. Funciones permitidas: exp, log, sqrt, sin, cos, tan, tanh, sinh, cosh, atan, Abs; constantes pi y E.
- `constantes` (opcional): valor y unidad de cada constante con nombre. Un número escrito en la expresión es adimensional.
- `e5-unidades <archivo>` te dice las unidades de tu expresión y si cuadran con las del objetivo (no es un envío).
