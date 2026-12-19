# MGT

Material de producto MGT. La documentación vive en `doc`. El código vive en `src/data`, `src/logic` y `src/ux`.

La hiperesfera se monta en la ruta `/mgt` de `@semantyk/www` (markup + arranque en `www`). El dibujo usa Three.js (`three` y `three/webgpu`) desde `src/logic`. No se copian `vendor/three*.js`.

UI viva (imperativa): `src/ux/{cromo,panel,morph,tooltip}.js`; átomos `src/ux/atoms/` (icono, botón); moléculas `src/ux/molecules/` (forma, select, cápsula); organismos `src/ux/organisms/` (gestos, escena, listas, espacio, metaformas, demos, cámara). Datos de metaformas en `src/data/metaformas.js`; geometría SVG en `src/logic/geometria.js`. Estilos en `www/public/mgt/` (`hiperesfera.css` importa tokens + atoms/molecules/organisms).
