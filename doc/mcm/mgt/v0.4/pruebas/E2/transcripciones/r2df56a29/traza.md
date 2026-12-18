1 | leí enunciado y datos | dato | entendí: record linkage A-B, lotes B con formato distinto | 
2 | revisé formatos de fecha por lote | dato | L2 y L3 usan MM/DD/AAAA (día>12 en 2ª posición), L1/L4/L5 DD/MM
3 | comparé orden de apellidos con fechas exactas por lote | dato | L3 tiene apellidos invertidos (materno paterno); resto normal
4 | vi municipios en B | dato | abreviaturas (V., R., Pto., S.), mayúsculas y erratas: normalizar y fuzzy contra lista de A
5 | primer modelo de puntaje (fecha/nombre/apellidos/municipio) + Hungarian, umbral 5 | modelo | 795 pares; bordes muestran gemelos (misma fecha y apellidos, nombre distinto) aceptados: castigar más nombre distinto
6 | decidí ponderar por frecuencia (nombres muy repetidos) y castigar años lejanos | modelo | coincidencias en nombres comunes valen menos
7 | añadí peso por frecuencia y castigo -6 a nombre distinto | modelo | gemelos bajan a ~2-4; brecha clara en ~4-6
8 | revisé bordes | medición | nombres compuestos con token extra (Liceju Lusa vs Lusa) castigados de más: suavizar si algún token coincide
9 | amplié bloqueo a fechas con 2 componentes distintos | modelo | muchos son homónimos (Lusa Chullomen...) pero algunos verdaderos con día±1 y año±1: graduar fecha por componente
10 | fecha graduada demasiado laxa (años de la misma década = 1 dígito) | modelo | zona 4.5-7.5 llena de homónimos: endurecer: 2+ componentes mal => -4 salvo diferencias de 1
11 | fecha endurecida, umbral 5.5, Hungarian; 1er envío | medición | ~810 pares
12 | revisé no emparejados con mejor candidato | dato | errores de fecha como desplazamiento en días (1957-12-04 vs 1958-01-03; 1972-02-29 vs 03-02): añadir distancia en días
13 | añadí distancia en días (≤3 días fuerte, ≤35 neutro), umbral 5.5, Hungarian | modelo | 812 pares; difiere de envío 1 en +3 pares; comprobé gemelos/hermanos Dogado bien separados
14 | envío 2 (sub8) como final | objetivo | doy por buena esta versión
