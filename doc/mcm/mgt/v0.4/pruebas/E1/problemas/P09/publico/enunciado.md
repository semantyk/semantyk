# Problema: círculos iguales en un cuadrado

Coloca 30 círculos iguales, sin solaparse, dentro del cuadrado unitario [0, 1] × [0, 1].

**Objetivo:** que el radio común r sea lo más grande posible.

**Respuesta:** un archivo de texto con 30 líneas `x y` (centros). El verificador calcula el mayor r posible para esos centros: r = mínimo entre la mitad de la menor distancia entre centros y la menor distancia de un centro al borde del cuadrado (los centros deben estar dentro del cuadrado).

El verificador devuelve r con 9 decimales. Ningún comando que ejecutes debe tardar más de 3 minutos.
