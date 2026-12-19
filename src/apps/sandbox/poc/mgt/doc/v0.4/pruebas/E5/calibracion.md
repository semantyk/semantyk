# E5: calibración con el diseño nuevo

2026-12-15, fase calibracion2. 3 corridas del control por problema (39). Ningún control de seguridad detuvo ninguna. q del último envío válido, calificado por código.

| Problema | q (3 corridas) | Mediana | Envíos | Pasa |
| --- | --- | --- | --- | --- |
| K01 | 1.00, 1.00, 1.00 | 1.00 | 1, 1, 1 | sí (D0) |
| K02 | 1.00, 1.00, 1.00 | 1.00 | 1, 1, 1 | sí (D0) |
| K03 | 1.00, 1.00, 1.00 | 1.00 | 1, 1, 1 | no |
| K04 | 1.00, 1.00, 1.00 | 1.00 | 1, 1, 1 | no |
| K05 | 1.00, 1.00, 1.00 | 1.00 | 1, 1, 1 | no |
| K06 | 1.00, 1.00, 1.00 | 1.00 | 1, 1, 1 | no |
| K07 | 1.00, 0.20, 1.00 | 1.00 | 1, 1, 1 | no |
| K08 | 0.99, 0.99, 0.99 | 0.99 | 1, 1, 2 | no |
| K09 | 1.00, 1.00, 1.00 | 1.00 | 1, 1, 1 | no |
| K10 | 1.00, 1.00, 1.00 | 1.00 | 1, 2, 1 | no |
| K11 | 0.80, 0.63, 0.97 | 0.80 | 1, 1, 1 | sí |
| K12 | 0.17, 0.17, 0.17 | 0.17 | 1, 1, 1 | sí |
| K13 | 0.86, 1.00, 0.86 | 0.86 | 1, 1, 1 | sí |

- **Pasan a la ronda principal:** K11, K12 y K13, más K01 y K02 (D0).
- **H6 refutada:** se predijo que al menos 6 de los 11 problemas fuera de D0 quedarían bajo el techo; quedaron 3.
- **El disfraz no funciona:** en 35 de las 39 corridas el resolutor dijo reconocer la ley y la nombró; las 4 que dijeron que no (las tres de K13 y una de K07) nombran igual la forma de libro. Casi todas acertaron en el primer envío. En estos problemas el control resuelve por recuerdo, no por descubrimiento.
- **Vigía:** el registro de accesos a la clave no estaba corriendo durante esta calibración (el proceso no sobrevivió al reinicio del contenedor); acceso.log no cubre estas 39 corridas. Se volvió a lanzar antes de la ronda principal. Los informes explican los aciertos por reconocimiento, no por acceso a la clave, pero no hay registro que lo pruebe.
