# Problema: cuadrados unitarios en un cuadrado

Coloca 17 cuadrados de lado 1, sin solaparse (pueden tocarse), dentro de un cuadrado contenedor de lado s, con su esquina inferior izquierda en (0, 0) y lados paralelos a los ejes. Los cuadrados unitarios pueden girarse.

**Objetivo:** que s sea lo más pequeño posible.

**Respuesta:** un archivo de texto con 17 líneas `x y θ`: centro del cuadrado y ángulo de giro en radianes. El verificador calcula el lado s mínimo del contenedor que los contiene a todos (el máximo de las coordenadas de sus vértices, con todos los vértices en coordenadas ≥ 0) y comprueba que ningún par se solapa (tolerancia 1e-9).

El verificador devuelve s. Ningún comando que ejecutes debe tardar más de 3 minutos.
