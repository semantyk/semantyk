# Problema

Cada línea de un espectro se identifica con dos enteros n < k. Los datos son todas las líneas medidas hasta ahora.

**Objetivo:** `lam`, longitud de onda de la línea [L].

**Variables:**

- `n`: primer número entero que identifica la línea [1]
- `k`: segundo número entero que identifica la línea (k > n) [1]

**Datos:** `datos.csv`, 12 mediciones con error de medición relativo de alrededor de 0.1 %. Unidades: M masa, L longitud, T tiempo, K temperatura.

**Qué se califica:** tu igualdad se usa para predecir el objetivo en casos que no están en los datos, también fuera del rango medido. Cuenta el error de esas predicciones.

**Respuesta:** un archivo JSON como este:

```json
{"expresion": "c1*x**2/(1+y)", "constantes": {"c1": {"valor": 3.2, "unidad": "L T^-1"}}}
```

- `expresion`: en sintaxis de Python/sympy, con las variables de arriba, constantes con nombre y números. Funciones permitidas: exp, log, sqrt, sin, cos, tan, tanh, sinh, cosh, atan, Abs; constantes pi y E.
- `constantes` (opcional): valor y unidad de cada constante con nombre. Un número escrito en la expresión es adimensional.
- `e5-unidades <archivo>` te dice las unidades de tu expresión y si cuadran con las del objetivo (no es un envío).
