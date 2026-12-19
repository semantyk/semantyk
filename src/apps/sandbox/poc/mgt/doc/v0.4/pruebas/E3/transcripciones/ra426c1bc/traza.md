1 | Leí enunciado, revision y datos | dato | Problema: reconstruir DAG transitivamente reducido desde tiempos de inicio/fin y manifiesto ruidoso
2 | Construí matrices inicio/fin por corrida y brecha S_y-F_x | medición | Violaciones (<-0.15) descartan ancestros; brechas ~0 ("tight") señalan padre directo último en terminar
3 | Grafo tight (nv=0, tight>=2): 56 aristas, DAG, sin redundantes, raíces T01,T09,T23,T28 | modelo | Coincide con fuentes cerca de t=0; buena base
4 | Contrasté manifiesto: 35 en grafo, 6 redundantes por cierre, 6 violadas, 2 solo 'before' | dato | Manifiesto ~ 12 erróneas; T35→T40 y T28→T25 dudosas
5 | Calibré retraso de lanzamiento con aristas tight: cola 0.15-0.5 frecuente | medición | Umbral 0.15 conservador; busqué candidatos con ventana 0.3-0.8
6 | Revisé corridas no explicadas por padres del grafo | modelo | T32→T02 explica corridas 60 y 41 (y T39 en 41): se añade; T28→T25 (manifiesto + hit -0.01 con T11 ausente) se añade
7 | Descarté T22→T41,T27→T41,T31→T20,T34→T02 | dato | Sus hits coinciden con padre ya conocido tight (coincidencias)
8 | T35→T40 (manifiesto, before, sin hits; T35 sumidero, siempre termina >=5 antes que T39) | supuesto | Datos no pueden refutar; prior del manifiesto ~ incluir
9 | Escribí revision/01 y envié resp1.json (59 aristas) | objetivo | Validación por mitades: 53/53 aristas coinciden, 0 violaciones
10 | Revisé tasa de arranques tardíos (>0.5) por nodo con todos los padres observados | verificación | Uniforme 10-27% (colas hasta ~3 u.); ningún nodo sugiere padre faltante; me quedo con envío 1
