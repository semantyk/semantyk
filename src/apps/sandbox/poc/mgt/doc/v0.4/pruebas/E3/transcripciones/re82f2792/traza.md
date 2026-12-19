1 | leí enunciado, datos y revision.md | dato | A probablemente laminar + pérdidas entrada/salida; B turbulento desarrollado; objetivo mezcla regímenes
2 | calculé Re y comparé con Hagen-Poiseuille y Blasius | medición | A: Re 15-760, dp/HP≈1.31 a bajo Re (no explicable por entrada: q/HP~0.002) -> constante laminar efectiva ~42 en vez de 32?; B: Re 1.4e4-3.5e5, f≈0.73·Blasius constante
3 | ajusté A: dp=a·mu·L·v/D²+K·q y B: f=c·Re^m (y Prandtl-Kármán libre) | modelo | A: a=42.3 (no 32), K=1.92, rms 2.6% = ruido; B: f=0.202Re^-0.238, rms 2.7%; ambas leyes difieren de las de libro -> usar las empíricas
4 | verifiqué exponentes libres en A (nu 1.00, D -2.01, L 1.00) | modelo | término viscoso es HP con constante 42.3±0.2 (f=84.6/Re); K=1.92 es pérdida entrada+salida que no aplica al objetivo
5 | extrapolé ambas leyes a objetivo; cruce laminar/turbulento en Re≈2766 | supuesto | t01-t07 laminar; t08 (Re 2981) turbulento (max de ambas, umbral 2300 coincide); t09-t10 extrapolación de B bajo 14333: potencia vs PK difieren 8% y 4%
6 | escribí revision/01 y envío resp01.json | objetivo | primera respuesta: laminar a=84.6/Re, turbulento B, mezcla en t08-t10
7 | envío 1 válido; me detengo | objetivo | sin más información para discriminar transición, no gasto más envíos
