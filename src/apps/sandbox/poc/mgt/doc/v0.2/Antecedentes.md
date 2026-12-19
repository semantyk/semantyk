<!--–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––
# `Antecedentes.md`
@organization: Semantyk
@project: Ecosystem

@file: This file defines the `Antecedentes.md` module.

@created: 2026-09-28 10:20
@modified: 2026-09-28 10:20

@since: 0.1.0-alpha.50
@version: 0.1.0-alpha.50

@author: Semantyk Team
@maintainer: Daniel Bakas <daniel@semantyk.com>
@copyright: Semantyk © 2026
–––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––-->

# Antecedentes y nicho intelectual del MGT

El **Modelo General de Transformación (MGT)** de Semantyk no nace en un vacío conceptual: hereda, integra y reformula veinticinco siglos de pensamiento sobre el cambio, distribuidos en al menos cuatro grandes tradiciones —filosofía de proceso, ontologías no-dualistas (orientales y occidentales), matemática categorial-computacional, e ingeniería del conocimiento contemporánea—. Su contribución no consiste en *inventar* sus piezas, sino en **reificar la correspondencia (Isología) como componente estructural obligatorio de una gramática unificada de la transformación**, articulada en siete posiciones, escalable del cosmos al restaurante, y simultáneamente computable sobre infraestructura semántica estándar (RDF/OWL/SPARQL). El MGT ocupa la intersección, hasta hoy escasamente habitada, entre la ambición ontológica de Whitehead o el pratītyasamutpāda y la tractabilidad operativa de las Triple Graph Grammars o el R2RML del W3C. Este capítulo recorre, componente por componente, los precedentes que respaldan al MGT, los que lo limitan y los que advierten sobre sus riesgos heredados.

## 1. Introducción: el problema que resuelve el MGT

El problema intelectual al que responde el MGT puede formularse así: **falta una gramática del cambio que sea simultáneamente filosófica y computacional, escalable y operativa, fiel a la pluralidad ontológica del mundo y susceptible de implementación en infraestructura contemporánea**. La filosofía clásica del proceso (Heráclito, Whitehead, Bergson) ofrece profundidad sin tractabilidad. La ingeniería del conocimiento (RDF, OWL, OBDA, model-driven engineering) ofrece tractabilidad sin ambición ontológica. Las tradiciones no-dualistas (Vedānta, taoísmo, madhyamaka) ofrecen una concepción del Fondo radicalmente escalable, pero sin formalismo. La matemática categorial (Eilenberg, Mac Lane, Lawvere) ofrece formalismo sin compromiso semántico explícito. **Cada una de estas tradiciones cubre una porción del problema; ninguna lo cubre entero**.

El MGT propone una arquitectura septenaria —Fondo → Forma Inicial → Isología Inicial → Metamorfosis → Isología Final → Forma Final → Fin— en la que cada posición responde a una pregunta categorial: *qué es, cómo es, equivale, cómo cambia, equivale, cómo será, para qué*. Las tres propiedades arquitectónicas (encadenamiento, recursividad/autorreferencia, homoiconicidad potencial) garantizan que esta gramática genere redes de transformación, se aplique a sí misma sin paradoja, y se serialice como datos. La hipótesis central de este capítulo es que **el MGT puede ser leído como punto fijo de una secuencia histórica largamente intuida pero nunca consumada**: la convergencia entre la metafísica del proceso, la lógica de las correspondencias y la pragmática del software semántico.

Posicionarlo en el paisaje exige tratar oriente y occidente con igual peso, ciencia y filosofía con la misma seriedad, e identificar honestamente los precedentes superficiales (donde la analogía es retórica) y los profundos (donde es estructural).

## 2. Antecedentes del Fondo: ontología escalable

El Fondo del MGT —ontología más fundamental del flujo, escalable desde el sustrato cósmico inefable hasta el contexto mundano declarado— hereda de dieciocho tradiciones validadas, ampliables por análogos físicos contemporáneos y por candidatos meritorios adicionales. La cualidad común exigida es triple: **no-dualismo o monismo de algún tipo, prioridad ontológica del sustrato sobre las cosas, y escalabilidad sin pérdida cualitativa**.

### 2.1 Las dieciocho fichas validadas, sintetizadas

El **Ṛta** védico (s. XV–X a.E.C., *Ṛgveda*) es el arquetipo histórico más antiguo del sustrato dinámico-normativo: orden cósmico-ritual-moral al que incluso los dioses obedecen. **Brahman/Ātman** (Upaniṣads, s. VIII–VI a.E.C., *Bṛhadāraṇyaka*) establece la ecuación Fondo = Sí-mismo y elimina la dualidad entre fundamento cósmico y fondo de la experiencia. El **Ápeiron** de Anaximandro (c. 610–546 a.E.C., DK 12B1) introduce en Occidente la primera abstracción de un sustrato cualitativamente neutro. El **Tao** de Laozi (s. VI–IV a.E.C., *Dao De Jing*) y el **Tao/Qi** radicalizado de Zhuangzi (s. IV–III a.E.C.) son paradigmas del Fondo procesual escalable: el Tao habita por igual en Hundun y en la habilidad del cocinero. El **Logos** de Heráclito (c. 540–480 a.E.C., DK B1, B50) muestra que el flujo no excluye fondo: la transformación misma posee gramática invariable. El **Ser** de Parménides (c. 515–450 a.E.C., DK B8) opera con asterisco: ofrece la unidad subyacente, pero su negación del cambio lo pone en tensión con el MGT.

El **Pratītyasamutpāda** (Buda, s. V a.E.C., *Mahānidāna Sutta*) invierte el sustancialismo: el Fondo *es* la red de condicionamientos. **El Bien / El Uno** de Platón (s. IV a.E.C., *República* VI; *Timeo*) duplica el legado: Bien-Uno como Fondo trascendente-fundante, y Khôra como Fondo receptivo-matricial. **Śūnyatā** de Nāgārjuna (c. 150–250 E.C., *Mūlamadhyamakakārikā* XXIV.18) es el Fondo paradójico que niega ser un fondo. **El Uno** de Plotino (c. 204–270, *Enéadas* V–VI) consolida el Fondo emanacionista. **Cittamātra/Ālaya-vijñāna** del Yogācāra (Asaṅga, Vasubandhu, s. IV–V) prefigura el Fondo como sustrato informacional-mnémico —análogo conceptual directo del *It from Bit* wheeleriano. **Advaita / Brahman nirguṇa** de Adi Śaṅkara (s. VIII–IX, *Brahmasūtra-bhāṣya*) ofrece la dualidad de niveles *vyavahārika/pāramārthika*: gramática explícita de escalabilidad. **Pratyabhijñā/Spanda** de Abhinavagupta (c. 950–1025) añade la dimensión vibrátil-poiética del Fondo.

En Occidente moderno, **Deus sive Natura** de Spinoza (*Ethica*, póstuma 1677) es la cima del monismo inmanente, con la distinción *Natura naturans / naturata* explicitando aspecto productor y aspecto producido. La **Identidad Absoluta** de Schelling (1801, *Darstellung*) reintroduce dinámica y polaridad en el Fondo monista. El **Geist/Absoluto** de Hegel (*Phänomenologie*, 1807; *Wissenschaft der Logik*, 1812) hace del Fondo un proceso autoexplicativo —gramática del propio devenir. El **monismo neutral** de William James (1904, "Does 'Consciousness' Exist?") y Bertrand Russell (*The Analysis of Mind*, 1921) propone una "estofa neutra" funcional-relacional, sin compromiso sustancialista, **probablemente el antecedente moderno más cercano al espíritu del Fondo del MGT**.

### 2.2 Análogos físicos contemporáneos

El **vacío cuántico** (Dirac 1927; efecto Casimir 1948) realiza físicamente el ápeiron: matriz indeterminada y pulsante. El **espaciotiempo emergente** (Verlinde, 2010, arXiv:1001.0785) y el **principio holográfico** ('t Hooft 1993; Susskind 1995; Maldacena AdS/CFT 1997) sugieren que el Fondo geométrico es derivado de un Fondo informacional más radical. **It from Bit** de John A. Wheeler (1989, Tokio) es el prototipo contemporáneo del Fondo informacional. **ER = EPR** (Maldacena & Susskind, 2013, arXiv:1306.0533) sugiere que la geometría espaciotemporal emerge del entrelazamiento —eco riguroso del *pratītyasamutpāda*. Las **redes de spin** (Penrose 1971; Rovelli & Smolin 1990) y la **causal set theory** (Bombelli, Lee, Meyer, Sorkin, 1987, *PRL* 59:521) proponen un Fondo combinatorio pre-geométrico. La **teoría de Wolfram / pancomputacionalismo** (Zuse 1969; Wolfram 2002, 2020) postula sustrato computacional discreto, aunque enfrenta críticas serias sobre falsabilidad.

### 2.3 Antecedentes adicionales detectados

Merecen mención el **Ungrund** de Jakob Böhme (*Aurora* 1612, *Mysterium Magnum* 1623) como Fondo radicalmente pre-ontológico; la **Natura naturans/naturata** escolástica (Eriugena, *Periphyseon*, s. IX) como anticipo medieval; el **campo unificado** einsteiniano y la teoría electrodébil (Glashow-Weinberg-Salam, 1967–1979) como encarnación científica del ideal monista; el **Ser-en-el-mundo** heideggeriano (*Sein und Zeit*, 1927, §§12–18) como modelo del Fondo-como-contexto-de-inteligibilidad; la **Khôra** platónica autónomamente; la **Buddha-natura/Tathāgatagarbha**; la **red de Indra** del Hua-yen (Fazang, s. VII–VIII); el **Ein Sof** cabalístico (*Zohar*, s. XIII); el **élan vital / durée** bergsoniano (1907, *L'Évolution créatrice*); la **creativity** whiteheadiana como categoría última (1929); y el **implicate order** de David Bohm (1980).

### 2.4 Crítica honesta de la escalabilidad

La pregunta decisiva es cuál tradición captura *mejor* la escalabilidad sin pérdida cualitativa que el MGT exige. **Los ganadores son Zhuangzi y el pratītyasamutpāda**. Zhuangzi explicita la escalabilidad como método: el Tao habita en Hundun, en el cuchillo del cocinero Pao Ding y "en la mierda y la orina" (cap. 22) sin degradarse. El pratītyasamutpāda, por ser Fondo relacional y no sustancialista, escala estructuralmente: la fórmula "esto siendo, aquello es" describe igual el origen del sufrimiento, la cosmogénesis y la receta de un restaurante. **La Advaita ofrece la gramática explícita de niveles** (*vyavahārika/pāramārthika*) y Spinoza la traducción occidental moderna; el monismo neutral aporta la formulación más austera funcional-pragmáticamente.

Fallan parcialmente el Ser parmenídeo (escala arriba pero no abajo: lo cotidiano queda como mera ilusión), el Uno plotiniano (demasiado trascendente para el restaurante), el Geist hegeliano (subordina el contexto mundano dialécticamente) y la Identidad Absoluta de Schelling (vulnerable a la crítica hegeliana de "la noche en que todas las vacas son negras"). Los análogos físicos contemporáneos —vacío cuántico, holografía, ER=EPR, causal sets, hipergrafos— son Fondos cosmológicos extraordinariamente potentes pero **estructuralmente no escalan al contexto cotidiano**: nadie sostendría que el Fondo de un restaurante son redes de spin. Su valor es analógico-paradigmático, no de aplicación directa. Heidegger contribuye al extremo mundano —el Fondo como contexto operativo— pero no escala al cosmos sin extensión analógica.

**Diagnóstico para el MGT**: la combinación óptima de antecedentes es Tao zhuangziano + pratītyasamutpāda como núcleo estructural, Advaita como dispositivo de niveles, Spinoza/monismo neutral como traducción occidental moderna, y modelos físicos contemporáneos como prueba de que el ideal sigue vivo en la frontera de la ciencia.

## 3. Antecedentes de la Forma: morfología y configuración

La Forma del MGT —configuración determinada del Fondo en un instante, lo que el Fondo "es" cuando se enfoca y delimita— hereda de tres linajes: la tradición esencialista (Aristóteles → escolástica), la morfología matemática-natural (Goethe → Thompson → Thom), y la tradición formal-computacional (categorías → tipos → autómatas).

El **eidos / morphē** aristotélico (*Metafísica* Z, s. IV a.E.C.) es el ancestro directo: Aristóteles desplaza el eidos platónico (Idea separada) hacia una forma inmanente que organiza la materia y constituye la *ousía* como acto frente a potencia. El **hilemorfismo** consolidado por Tomás de Aquino (s. XIII, *Summa Theologiae* I, qq. 75–76) requiere un matiz crítico: aunque tradicionalmente presentado como superación del dualismo platónico, autores como Laín Entralgo lo describen como dualismo *sui generis* —materia y forma son co-principios reales irreductibles—. **El MGT se distancia explícitamente**: la Forma no es entidad complementaria a un sustrato material, sino *configuración* del propio Fondo enfocada; no hay dos cosas, sino dos modos de pensar lo mismo.

**Goethe** (*Versuch die Metamorphose der Pflanzen zu erklären*, 1790) inaugura la morfología comparada con la *Urpflanze* —tipo intuido, prototipo ideal no empírico— y opera con procesos de expansión, contracción e intensificación. Influye directamente en Hegel y, vía Owen, en la morfología británica. **D'Arcy Wentworth Thompson** (*On Growth and Form*, 1917) introduce el método de transformaciones: las diferencias morfológicas entre especies se representan como deformaciones de coordenadas cartesianas. Las Formas devienen puntos en un espacio continuo de transformaciones —prefiguración directa de la idea MGT de Forma como configuración paramétrica reconfigurable.

**René Thom** (*Stabilité structurelle et morphogénèse*, 1972) generaliza con un formalismo topológico-dinámico: las formas estables son atractores de campos vectoriales, los cambios cualitativos son catástrofes elementales (pliegue, cúspide, cola de milano, mariposa, umbílicas). En el MGT, las Formas pueden leerse como atractores estables en el espacio del Fondo, las metamorfosis como bifurcaciones entre cuencas. La **Gestalt** de Wertheimer, Köhler y Koffka (c. 1912) aporta el principio holista: la Forma como totalidad emergente con leyes propias (*Prägnanz*), irreducible a la suma de partes.

La distinción crítica con **Whitehead**, ya investigada previamente, debe integrarse aquí con precisión: las Formas del MGT corresponden estructuralmente a las **societies** whiteheadianas (entidades macroscópicas con orden personal/serial, rocas, árboles, personas, electrones, conceptos), *no* a las **actual occasions** (eventos microscópicos atómicos). Confundir ambos niveles colapsa la granularidad: una ocasión actual sería en el MGT a lo sumo un instante de Metamorfosis o un microestado, no la Forma misma. Esta distinción inocula al MGT contra la lectura como ontología puntual de eventos à la Russell.

En la tradición formal, las **estructuras de Bourbaki** (desde 1939) ofrecen el lenguaje técnico para hablar de Formas como esquemas instanciables. Los **objetos** de Eilenberg y Mac Lane (*Trans. AMS* 58, 1945) son la abstracción mínima: una Forma se identifica por sus morfismos —lección reforzada por el lema de Yoneda—. Los **tipos** de Martin-Löf (1972) y la **teoría univalente** de Voevodsky (HoTT, c. 2009–2013) sitúan la Forma en el nivel lógico-fundacional, donde las identificaciones entre Formas son ellas mismas Formas (caminos). Los **estados** en autómatas (Turing 1936; Rabin-Scott 1959; Mealy 1955; Moore 1956) y los **lugares y marcados** en redes de Petri (Carl Adam Petri, *Kommunikation mit Automaten*, TH Darmstadt 1962) modelan Formas discretas en el plano computacional asíncrono y concurrente —el modelo canónico de "Forma → Metamorfosis → Forma" explícitamente granulado.

## 4. Antecedentes de la Metamorfosis: procesos del cambio

La Metamorfosis del MGT —proceso de transformación con tres modalidades: agente externo, autopoiética, e inmanente/sin agente— es el componente más densamente precedido en la historia del pensamiento: prácticamente toda filosofía no-eleática del cambio aporta materiales.

**Heráclito** (s. VI–V a.E.C., DK B12, B49a, B91) inaugura con el *panta rhei* la prioridad ontológica del fluir; los fragmentos auténticos del río fundan toda ontología procesual posterior. La frase literal "*panta rhei*" es atribución doxográfica posterior (Simplicio, *Crátilo*), no fragmento directo. En China, el ***I Ching*** (núcleo Zhou, c. s. IX–VIII a.E.C.; comentarios *Shi Yi* s. V–III a.E.C.) funciona como **sistema operacional discreto-combinatorio de transformaciones**: 64 hexagramas como Formas, líneas cambiantes como Metamorfosis, consulta oracular como procedimiento. Leibniz (correspondencia con Bouvet, 1701) reconoció en él una versión binaria temprana. El ***wu wei*** (無為) taoísta —no-acción, no-forzar, alineación con *ziran*— es el antecedente más limpio para la modalidad **inmanente / sin agente**: el cambio como despliegue espontáneo del Fondo. El ***pratītyasamutpāda*** budista, ya tratado como Fondo, opera también como teoría del cambio: la Metamorfosis no es transición entre sustancias sino redistribución de una red causal-condicional.

Las **dialécticas** —eleática (Zenón, paradojas del movimiento), socrática (*elenchus*), platónica (*diairesis* y *synagoge*), trascendental kantiana (*KrV*, 1781), hegeliana (*Wissenschaft der Logik*, 1812; con la advertencia explícita de que **Hegel no usa la fórmula tesis-antítesis-síntesis**, atribuible a Chalybäus 1837), y marxista-engelsiana (*Anti-Dühring*, 1878; *Dialektik der Natur*, 1925, póstumo)— proveen el modelo lógico-procesual de cómo una Forma genera, por contradicciones internas, su transformación. Aportan especialmente al agente *inmanente*: en Hegel, Marx o Engels, el cambio brota del propio contenido. El **Werden (devenir)** hegeliano (*WdL* I) es la formulación filosófica más radical: ni el ser ni la nada son inteligibles aisladamente; lo primero pensable es la metamorfosis misma. El MGT, al hacer de la Metamorfosis posición primaria en su gramática, es deudor implícito.

**Bergson** (*L'Évolution créatrice*, 1907) ofrece la fenomenología más fina del cambio: la *durée* como tiempo cualitativo continuo, irreducible a sucesión de estados; el *élan vital* como fuerza creadora de novedad genuina. **Whitehead** y la **concrescencia** (*Process and Reality*, 1929; ya investigada previamente) modelan la Metamorfosis micro-eventual donde "the many become one and are increased by one"; **Hartshorne** (*Creative Synthesis*, 1970) la depura eliminando los eternal objects.

**Gilbert Simondon** (*L'individu et sa genèse physico-biologique*, defensa de tesis 1958, publicación 1964; tesis complementaria *Du mode d'existence des objets techniques*, 1958) es **probablemente el antecedente filosófico más relevante** después de Whitehead. Su crítica explícita al hilemorfismo (la oposición materia/forma oculta el régimen real de la individuación), su prioridad del proceso sobre el producto (la Forma como precipitado), su concepto de **metaestabilidad** del campo preindividual (con energía potencial y disparidad), y la modalidad inmanente del cambio (las tensiones del campo son su propio motor) son insumos casi perfectos para el MGT. La transducción simondoniana —propagación estructurante como en la cristalización— es modelo arquetípico de Metamorfosis ontogenética.

En el plano científico-técnico, **W. Ross Ashby** (*Design for a Brain*, 1952; *An Introduction to Cybernetics*, 1956) modela la Metamorfosis como transición entre estados con regulación: homeostasis, ultra-estabilidad, ley de variedad requerida ("*solo la variedad puede absorber variedad*"). El **Homeostat** (1948) es el dispositivo paradigmático. **Ilya Prigogine** (Nobel 1977; *La Nouvelle Alliance*, 1979; *From Being to Becoming*, 1980) ofrece el modelo físico-químico de metamorfosis sin agente externo: estructuras disipativas, rupturas espontáneas de simetría en puntos de bifurcación. **Maturana y Varela** (*De máquinas y seres vivos*, Santiago 1973 —no 1972, corrección verificada—; *Autopoiesis and Cognition*, Reidel 1980) definen la **autopoiesis** como red de procesos autoproducidos —modelo prototípico de la modalidad autopoiética del MGT.

Los **morfismos y funtores** categoriales (Eilenberg-Mac Lane 1945) proveen la jerarquización formal limpia: Forma = objeto, Metamorfosis = morfismo, transformación natural = "Metamorfosis sobre Metamorfosis". El **cálculo de situaciones** de McCarthy y Hayes (*Machine Intelligence* 4, 1969) introduce el esquema lógico *Result(a, s) = s'* y el célebre *frame problem* —formalización temprana de la modalidad con agente externo—. El **cálculo de eventos** de Kowalski y Sergot (*New Generation Computing* 4, 1986) reifica las Metamorfosis como entidades de primer orden con identidad temporal: predicados *Initiates*, *Terminates*, *HoldsAt*, *Happens*. La **teoría de constructores** de Deutsch y Marletto (*Synthese* 190, 2013; *Proc. Roy. Soc. A* 471, 2015) es el marco contemporáneo más afín: la realidad se describe en términos de qué tareas (transformaciones) son posibles e imposibles, con constructores explícitos. Las **Abstract State Machines** de Yuri Gurevich (1985–1995–2000) son la formalización computacional más general del esquema "estado-como-álgebra → regla-de-actualización → estado'" a cualquier nivel de abstracción manteniendo isomorfía paso-a-paso con el algoritmo modelado.

## 5. Antecedentes de las Isologías: la contribución más original

Esta es la sección más importante del capítulo, porque las **Isologías son la contribución más genuinamente original del MGT** y, por ello, la que requiere la justificación más matizada. Una Isología es un artefacto ontológico de correspondencia con dos extremos asimétricamente anclados (uno en una Forma, otro en la Metamorfosis), que opera como "tubería" del Fondo y responde a "¿equivale?". El MGT incorpora dos Isologías obligatorias: Inicial (Forma Inicial ↔ Metamorfosis) y Final (Metamorfosis ↔ Forma Final).

**Ningún antecedente individual realiza la conjunción específica de propiedades que el MGT exige**. Lo que sigue son veintinueve precedentes parciales que iluminan distintas facetas.

### 5.1 Antecedentes matemáticos y lógicos

La **igualdad matemática "="** (Robert Recorde, *The Whetstone of Witte*, 1557) es la primitiva sintáctica mínima: artefacto bidireccional que media entre dos lados y autoriza sustitución *salva veritate*. Pero es simétrica pura, adimensional, proposicional, no estructural. La **correspondencia de Curry-Howard** (Curry 1934; Howard 1969, publ. 1980) es la **isología paradigmática**: dos dominios formalmente distintos —lógica intuicionista y λ-cálculo tipado— en correspondencia profunda y constitutiva (proposiciones = tipos, pruebas = programas). Tiene dos extremos anclados, pero es simétrica entre dos órdenes del mismo nivel (estáticos, formales) y carece de heterogeneidad ontológica Forma/Metamorfosis. El **teorema de Noether** (*Invariante Variationsprobleme*, 1918) establece la correspondencia simetría ↔ ley de conservación: estructural y necesaria entre dos órdenes heterogéneos del discurso físico. Pero es meta-ley descubierta, no artefacto reusable.

Los **funtores adjuntos** (Daniel Kan, *Trans. AMS* 87, 1958; Lawvere, "Adjointness in Foundations", *Dialectica* 1969) son **probablemente el antecedente matemáticamente más fino**: F ⊣ G es correspondencia bidireccional pero asimétrica (libre/olvidadiza), formalizando relaciones conceptuales como síntesis vs. análisis, sintaxis vs. semántica. La Isología comparte esta asimetría direccional. Pero la adjunción vive enteramente en Cat: sus extremos son funtores, no objetos heterogéneos como Forma vs. Metamorfosis. El **lema de Yoneda** (Nobuo Yoneda, *J. Fac. Sci. Univ. Tokyo* 7, 1954) formaliza la intuición estructuralista —un objeto está completamente determinado por sus relaciones—; resuena con el espíritu relacional-constitutivo de la Isología, pero es lema descriptivo, no artefacto productivo.

La **equivalencia de categorías** y los grados de igualdad (isomorfismo, equivalencia, equivalencia débil, Morita-equivalencia) sugieren que el MGT puede admitir variantes graduadas de Isología. La **teoría de tipos univalente / HoTT** de Voevodsky (LMU Munich 2009; libro IAS Princeton 2013) es la articulación filosóficamente más radical de "equivalencia ≡ identidad": (A = B) ≃ (A ≃ B). Es el antecedente más cercano a la pretensión semántica de la Isología, aunque opera dentro de un mismo universo de tipos. La **bisimulación** (David Park, LNCS 104, 1981; Robin Milner, *Communication and Concurrency*, 1989) captura equivalencia comportamental en sistemas de transición —compatible con el respeto al *flujo* que la Isología exige—, pero es simétrica.

### 5.2 Antecedentes computacionales

La **teoría de instituciones** de Joseph Goguen y Rod Burstall (LNCS 164, 1984; *JACM* 39, 1992) reifica las traducciones entre lógicas como morfismos de instituciones, con condición de satisfacción que conmuta con cambio de notación —Isología-de-Isologías a nivel meta—. Su pragmatismo (CASL, Maude, Hets) prefigura la combinación ambición-ontológica + tractabilidad que el MGT pretende. **Las Triple Graph Grammars de Andy Schürr** (*WG '94*, LNCS 903, 1995; revisión Schürr-Klar 2008) son **el precedente técnico más cercano**: una TGG produce un grafo fuente, un grafo objetivo y un **grafo de correspondencia G_C** con morfismos G_S ← G_C → G_T. La arquitectura span-de-correspondencia es estructuralmente isomorfa a la Isología con dos extremos anclados; bidireccionales (Inicial/Final en germen); implementadas industrialmente (eMoflon, Henshin). **Lo que les falta es la ambición ontológica del MGT**: G_S y G_T son grafos del mismo tipo, no Forma vs. Metamorfosis ontológicamente distintas; no transportan un Fondo; no escalan a una cosmología; viven en el dominio MDE/CASE.

Los **mappings OBDA** (Calvanese, De Giacomo, Lembo, Lenzerini, Rosati; familia DL-Lite *J. Autom. Reason.* 2007; sistema *Ontop*, c. 2012–2017; estándar **R2RML** W3C Rec. 27 sept. 2012) son la realización industrial más rigurosa de una Isología en informática: artefactos reificados, declarativos, ejecutables que conectan lo relacional con lo ontológico. Tienen ancla Forma (esquema relacional) y ancla "metamorfósica" (vocabulario ontológico). Pero son típicamente unidireccionales y carecen de doctrina del Fondo. **owl:sameAs** (W3C 2004; OWL 2 en 2009) es notoriamente sobreusado (fenómeno *sameAs explosion*; Halpin et al. 2010); **SKOS** (W3C 2009, *exactMatch*, *closeMatch*, *broadMatch*) reconoce niveles graduados de equivalencia, paralelo a la observación matemática sobre tipos de igualdad. **QVT** (OMG 2008) y **ATL** (Jouault et al., INRIA, 2006) en Model-Driven Engineering ofrecen reglas de transformación bidireccionales en QVT-Relations y reglas matched/lazy en ATL —idéntica crítica que TGG y OBDA—. **RDF-star** (CG draft 13 abril 2021; WG 2022+) reifica las relaciones como ciudadanas de primera clase, sustrato técnico natural sobre el que el MGT puede serializar Isologías, aunque no impone gramática.

### 5.3 Antecedentes filosóficos

La **prehensión whiteheadiana** (*Process and Reality*, 1929) es comparable estructuralmente a la Isología en cuanto pieza arquitectónica de relación cosmológica. **Diferencia crucial y honesta**: la prehensión es un **acto temporal del sujeto** que prehende; la Isología es un **artefacto estructural** anclado en el plano ontológico, previo e independiente del acto de cualquier sujeto. Whitehead tematiza el verbo aprehender; el MGT reifica el sustantivo correspondencia. Confundirlas borra la distinción acto/estructura que el MGT necesita preservar para escalar sin sujetos. Los **objetos eternos** whiteheadianos median entre ocasiones por participación común, no por enlace estructural; son entidades de un tipo ontológico (posibilidades puras), no tuberías bidireccionales con dos extremos.

La **semiótica triádica de Peirce** (*Collected Papers*, 1931–58; "On a New List of Categories" 1867) introduce la relación irreducible representamen–objeto–interpretante. La Isología funciona parcialmente como signo peirceano sin interpretante explícito, pero la semiosis es triádica e irreducible —el MGT internaliza el "interpretante" en el flujo del Fondo. **Saussure** (*Cours de linguistique générale*, 1916) formaliza la dualidad estructural significante/significado, matriz del estructuralismo s. XX; la arbitrariedad saussureana del enlace es opuesta a la necesidad estructural de la Isología MGT. **Lakoff y Johnson** (*Metaphors We Live By*, 1980) muestran que la cognición opera proyectando dominio fuente sobre dominio meta —**isología cognitiva** sistemática—; el MGT puede leerse como abstracción ontológica del mapping metafórico. **Lévi-Strauss** (*Anthropologie structurale*, 1958) descubre homologías estructurales entre dominios culturales heterogéneos. **Fauconnier y Turner** (*The Way We Think*, 2002) refinan la metáfora con la integración conceptual en cuatro espacios: dos inputs, un *generic* y un *blended*, donde emerge estructura nueva.

### 5.4 Antecedentes místico-cosmológicos

El **yin-yang** (cosmología china desde *I Ching*; Zou Yan s. III a.E.C.) es **la Isología cosmológica arquetípica**: dos polos asimétricamente anclados, mutuamente referidos, por los que fluye el *qi*. El símbolo *taijitu* es la diagramatización pictórica más antigua de "tubería con dos extremos en flujo". ***Tat tvam asi*** ("Eso eres tú", *Chāndogya Upaniṣad* 6.8.7, c. 800–600 a.E.C.) es la **Isología soteriológica suprema**: identifica dos polos ontológicos máximamente distantes —Absoluto cósmico y Sí-mismo individual— en correspondencia constitutiva. Schopenhauer la consideraba la cumbre filosófica de la humanidad. La ***Tabula Smaragdina*** hermética ("*Quod est superius est sicut quod est inferius*"; versiones árabes más antiguas en *Sirr al-Khalīqa*, s. VIII–X) sostiene la Isología ontológica vertical macrocosmos/microcosmos; en alquimia, justifica la operatividad del Arte. Las **correspondencias swedenborgianas** (*Arcana Coelestia*, 1749–56) y la **cábala** (*Sefer Yetzirah*, s. III–VI; *Zohar*, s. XIII) son redes densas de Isologías escalables entre niveles ontológicos, teológicamente densas pero epistemológicamente cerradas.

### 5.5 Antecedentes científicos

La **dualidad onda-partícula** (Louis de Broglie, *Recherches sur la théorie des quanta*, 1924) es Isología cuántica fundamental: dos descripciones aparentemente incompatibles ligadas por correspondencia exacta λ = h/p. Las **dualidades en física teórica** —**AdS/CFT** (Maldacena, hep-th/9711200, 1997; estatus epistémico cauteloso: es estrictamente conjetura), T-dualidad, S-dualidad (Montonen-Olive 1977; Seiberg-Witten 1994)— son Isologías profundas entre teorías completas con diccionario de traducción preciso. La distinción **homología/analogía** en biología (Richard Owen, *Lectures*, 1843; reinterpretación darwiniana 1859) es tipología de Isologías biológicas con causas ontológicas distintas (descendencia común vs. convergencia funcional). El **knowledge level** de Allen Newell (*AI* 18, 1982) establece que entre niveles de descripción debe haber correspondencia rigurosa —Isología epistémica entre niveles—, sin la cual no hay coherencia entre conocimiento y ejecución.

### 5.6 Síntesis crítica: ¿qué hace originales a las Isologías del MGT?

Tras revisar veintinueve antecedentes parciales, la conclusión es matizada y honesta: **la Isología no es un concepto inédito en sus materias primas**, pero la conjunción específica de cinco propiedades que el MGT le impone no se encuentra realizada en ningún antecedente individual. Estas propiedades son:

**(a) Componente estructural obligatorio de una gramática unificada.** Casi todos los antecedentes son ejemplos sueltos de correspondencia (Curry-Howard, AdS/CFT, *tat tvam asi*), técnicas locales (TGG, R2RML, ATL) o meta-teorías sobre relaciones (instituciones, Yoneda, adjunciones). Ninguno reifica la correspondencia como pieza obligatoria de una gramática general del Ser.

**(b) Anclaje obligatorio en Forma + Metamorfosis con asimetría ontológica.** Los antecedentes con dos polos son típicamente homogéneos (Saussure, Lakoff, TGG) o epistémicamente asimétricos (fuente/meta cognitiva). Los antecedentes con asimetría ontológica fuerte (prehensión whiteheadiana, *tat tvam asi*) carecen de formalización. Solo las TGG combinan asimetría operativa + formalización, pero su asimetría no es ontológica.

**(c) Función de tubería del Fondo escalable.** Casi ningún antecedente incorpora explícitamente una sustancia que fluye a través de la correspondencia. Las dualidades físicas y AdS/CFT lo prefiguran; yin-yang y la prehensión también, en clave mítica. Pero ninguno hace del Fondo entidad gramaticalmente computable.

**(d) Combinación ambición ontológica + tractabilidad computacional.** Aquí está, quizás, **la innovación más distintiva**. Los antecedentes místico-cosmológicos tienen ambición ontológica pero cero tractabilidad. Los computacionales tienen tractabilidad pero ambición ontológica deliberadamente nula. Whitehead tiene ambición máxima pero opacidad computacional total. **El MGT pretende, posiblemente por primera vez de manera explícita, hacer convivir las dos exigencias** vía RDF/OWL/SPARQL.

**(e) Simetría procesual Inicial / Final.** La doble Isología es bidireccional estructuralmente simétrica, ausente en los precedentes (mappings OBDA unidireccionales; TGG bidireccionales sin polaridad ontológica; prehensión unidireccional desde el sujeto; *tat tvam asi* estática).

**El precedente técnico más cercano** es **Triple Graph Grammars** (Schürr 1994): comparte arquitectura span con grafo de correspondencia; le falta la ambición ontológica. **El precedente filosófico más cercano** es la **prehensión whiteheadiana** (1929): comparte la centralidad cosmológica de la relación; le falta la reificación estructural y la tractabilidad. **El precedente matemático más cercano** es la **adjunción de Kan-Lawvere** (1958/1969): comparte la asimetría direccional formal; le falta la heterogeneidad ontológica de los polos.

La originalidad del MGT no reside en inventar la idea de correspondencia —milenaria— sino en **reificarla como artefacto operativo de una gramática ontológica unificada y computable**.

## 6. Antecedentes del Fin: teleología bajo control

El Fin del MGT —razón de ser bidireccional: orientativa hacia adelante, validadora hacia atrás— rehabilita la teleología contra el rechazo moderno sin caer en finalismos cósmicos ingenuos. Veinte antecedentes principales lo respaldan, agrupables en cuatro líneas: clásica/escolástica, moderna inmanente, naturalizada contemporánea, y científica-formalizada.

La **causa final aristotélica** (*Física* II; *Metafísica* V, XII; s. IV a.E.C.) es la referencia fundacional: en la doctrina de las cuatro causas, el *τέλος* es "aquello para lo cual" y se aplica tanto a entes naturales (la bellota tiende al roble) como a artefactos. Crucialmente, en la *physis* el fin es **inmanente** —no requiere agente intencional externo—. El MGT recupera la estructura cuádruple pero rehúye el cosmos jerárquico (Primer Motor) y el esencialismo. La **entelequia** aristotélica (*De Anima* II; *Met.* IX) como acto pleno fue malusada por **Hans Driesch** (*Gifford Lectures* 1906–08, *The Science and Philosophy of the Organism*, 1908) que la convirtió en factor cuasi-mental tras los experimentos con erizos de mar. La crítica científica (Crick, Monod) la barrió por gratuita —**lección clave para el MGT: el Fin debe permanecer componente estructural funcional, no sustancia añadida**—.

**Anaxágoras** (s. V a.E.C., DK B12) introduce el *Νοῦς* como principio ordenador —antecedente más antiguo de un principio direccional, pero criticado por Sócrates en el *Fedón* 97b–99c como *deus ex machina*—. La **Stoa** (Zenón de Citio, Crisipo, s. III a.E.C.) elabora el Logos cósmico providencial; teleología fuerte que el MGT rechaza explícitamente.

En la modernidad temprana, **Bacon** (*Novum Organum*, 1620), **Descartes** (*Principia*, 1644) y **Spinoza** (*Ethica* I, Apéndice, 1677) expulsan las causas finales de la *philosophia naturalis*. Pero Spinoza simultáneamente preserva una direccionalidad inmanente: el ***conatus*** (*Ethica* III p6–9) como esfuerzo de cada cosa por perseverar en su ser, esencia actual de cada modo finito. **Es el modelo paradigmático de teleología inmanente sin trascendencia** y antecedente directo de autopoiesis y FEP. **Leibniz** (*Théodicée* 1710, *Monadología* 1714) reconcilia causalidad final y eficiente como dos niveles paralelos (Mon. §§78–79), antecedente del mejor mundo posible —teleología cósmica que el MGT rechaza— pero también de la coexistencia de descripciones eficiente e intencional —que el MGT acepta—.

**Kant** (*Kritik der Urteilskraft*, 1790, §§64–68, 75–78) ofrece el modelo filosóficamente más sofisticado: la teleología como principio **regulativo del juicio reflexionante**, no constitutivo —debemos juzgar los organismos *como si* fueran productos de un entendimiento intuitivo, sin comprometernos ontológicamente—. El **Naturzweck** (fin natural) tiene partes recíprocamente causa y efecto: auto-organización. Inspira directamente las teorías contemporáneas de autoorganización (Varela, Kauffman). **Hegel** (*Lecciones sobre la filosofía de la historia universal*, 1837) representa la **teleología fuerte que el MGT debe evitar**: Endzweck único, *List der Vernunft*, historicismo. La crítica de Popper (1945) es relevante.

**Schopenhauer** (*Die Welt als Wille und Vorstellung*, 1818) aporta la idea decisiva de **teleología sin telos**: la voluntad es impulso ciego sin meta. **Nietzsche** y la *Wille zur Macht* (con cautela: distinguir notas póstumas auténticas de la edición Förster-Nietzsche manipulada) radicaliza: dirección sin destino. **Heidegger** (*Sein und Zeit*, 1927, §§39–44, 65–66) ofrece el **Sorge** como estructura proyectiva del Dasein: ser-ya-adelante-de-sí, facticidad, ser-junto-a-los-entes. Justifica que el Fin sea estructural, no añadido —aunque restringido al Dasein humano—.

**Whitehead** (1929) propone el ***subjective aim*** derivado del polo primordial divino: teleología micro-procesual, plural, bidireccional (initial aim → satisfaction). Útil para el MGT depurado de su anclaje teológico.

La línea contemporánea naturalizada es el corazón del posicionamiento del MGT. **Bernard** (*Introduction*, 1865) acuña *milieu intérieur*; **Cannon** (*The Wisdom of the Body*, 1932) introduce *homeostasis* —teleología minimalista, mensurable, anti-vitalista—. **Rosenblueth, Wiener y Bigelow** ("Behavior, Purpose and Teleology", *Philosophy of Science* 10, 1943) y **Wiener** (*Cybernetics*, 1948) rehabilitan la teleología en lenguaje científico riguroso: comportamiento propositivo = retroalimentación negativa hacia setpoint. **Pittendrigh** acuña **teleonomía** en *Behavior and Evolution* (1958, p. 394); **Ernst Mayr** la desarrolla ("Cause and Effect in Biology", *Science* 134, 1961; "Teleological and Teleonomic", 1974) restringiéndola a sistemas con programa codificado internamente. **Es la versión más respetable y aceptada en biología contemporánea**, aunque críticas recientes (Corning, Kauffman, Noble, *Evolution "On Purpose"*, MIT 2023) abogan por su extensión al comportamiento agencial.

**Maturana y Varela** (1973) integran la autopoiesis como teleología operacional: el sistema mantiene su organización característica sin propósito externo. La filosofía analítica de la función ofrece tres herramientas: **Larry Wright** ("Functions", *Phil. Review* 82, 1973) etiológica; **Robert Cummins** ("Functional Analysis", *J. Phil.* 72, 1975) sistémica/causal-role; **Ruth Millikan** (*Language, Thought, and Other Biological Categories*, MIT 1984) etiológica selectivista con normatividad biológica (*proper functions*). El MGT puede combinarlas: el Fin como contribución a la capacidad transformadora del sistema (Cummins) anclada en historia de selección o diseño (Wright/Millikan).

**Karl Friston** (*Nature Reviews Neuroscience* 11, 2010; *active inference*; *Markov blankets*) ofrece la **forma matemática contemporánea de la teleología**: todo sistema persistente minimiza una cota superior de la sorpresa sensorial —energía libre variacional—. Es teleología sin alma, completamente naturalizada y operacionalizada. Encaja perfectamente con el Fin bidireccional MGT: la energía libre esperada (futuro) orienta la acción; la variacional (pasado/presente) valida la inferencia. **Cautela**: el estatus epistémico del FEP está disputado (Raja et al. 2022, "The Emperor has no Blanket"; Colombo & Wright; Andrews); no debe presentarse como ley física sino como propuesta unificadora con virtudes formales.

En ingeniería, **control PID** (Minorsky 1922), **agentes con función de utilidad** (Russell-Norvig, *Artificial Intelligence: A Modern Approach*, 1995ss.) y **reinforcement learning** (Sutton-Barto, 1998, 2018) demuestran pragmáticamente que el Fin es estructuralmente ineludible en cualquier sistema transformacional ingenieril. El *alignment problem* en IA (Goodhart, reward hacking) muestra precisamente la importancia del Fin como componente *validador*.

### 6.1 Síntesis: la posición teleológica más defendible

El MGT debe articular una **arquitectura en capas** que combina **conatus spinoziano** (núcleo: auto-mantenimiento sin trascendencia), **autopoiesis** (puente biológico-sistémico), **teleonomía mayriana extendida** (legitimidad biológica y selectiva), **subjective aim whiteheadiano depurado** (procesualidad bidireccional), y **Free Energy Principle** (formalización matemática operacionalizable). Esta arquitectura es **inmanente** (Spinoza), **plural** (Whitehead), **regulativa** (Kant), **naturalizable** (Friston, Wiener, Mayr) y **direccional sin destino** (Schopenhauer, Nietzsche). Evita simultáneamente Escila (finalismo cósmico ingenuo: Hegel, Stoa, Leibniz teodicea) y Caribdis (mecanicismo plano: Bacon, Descartes positivista, eliminacionismo).

## 7. Antecedentes de las propiedades arquitectónicas

### 7.1 Encadenamiento

La **composición de morfismos** categorial (Eilenberg-Mac Lane, *Trans. AMS* 58, 1945), con asociatividad e identidades, es la columna formal: si una instancia MGT₁ produce una Forma Final que es Forma Inicial de MGT₂, MGT₂∘MGT₁ debe ser asociativa con cualquier MGT₃ posterior. Los **nexus y sociedades** whiteheadianos (1929) son cadenas históricas y geométricas de prehensiones —antecedente metafísico mayor—. Los **doce nidānas** del pratītyasamutpāda (canon budista, *Saṃyutta Nikāya* 12), con la fórmula *idappaccayatā* presentable en orden directo (*anuloma*) o inverso (*paṭiloma*), son el ejemplo histórico-filosófico más antiguo y robusto de red de eslabones causales. Las **cadenas de Markov** (Markov 1906) ofrecen el modelo matemático mínimo, con propiedad markoviana como caso degenerado del encadenamiento MGT (que admite dependencias no-markovianas, ramificaciones y memoria). La **composición de funciones** (Frege 1879; lambda-cálculo de Church 1932–36) es la abstracción computacional canónica. Los **workflow patterns** de van der Aalst et al. (*Distributed and Parallel Databases* 14, 2003) catalogan veinte patrones empíricos (*sequence, parallel split, synchronization, exclusive choice, multi-merge, arbitrary cycles*) que el MGT operativo debe poder expresar.

### 7.2 Recursividad, autorreferencia y punto fijo

**Gödel** (1931, *Über formal unentscheidbare Sätze*) demuestra que la autorreferencia formal es posible pero tiene precio: la incompletitud. Si el MGT pretende describirse a sí mismo, hereda la advertencia: habrá verdades sobre el MGT indemostrables dentro del MGT. **Hofstadter** (*Gödel, Escher, Bach*, 1979; *I Am a Strange Loop*, 2007) formaliza el concepto de *strange loop* —jerarquía entrelazada en la que recorrer niveles devuelve al punto de partida—. La autorreferencia coherente del MGT es exactamente un strange loop.

**El teorema del punto fijo de Lawvere** (*LNM* 92, 1969) es el antecedente formal por excelencia: en cualquier categoría cartesiana cerrada, si existe un morfismo point-surjective f: A → B^A, entonces todo endomorfismo g: B → B tiene punto fijo. **Unifica** Cantor, Russell, Gödel, Tarski, Turing y los combinadores de punto fijo del lambda-cálculo. Si el MGT se modela como endofunctor sobre una categoría de Formas, Lawvere garantiza fixpoints bajo condiciones suaves —**la autorreferencia coherente del MGT no es milagro sino propiedad estructural derivable**—. El **combinador Y de Curry** (Y = λf.(λx.f(xx))(λx.f(xx))) y la **recursión primitiva y μ-recursión** de Gödel-Kleene proveen la base computacional de la recursión efectiva. El **teorema de recursión de Kleene** (1938) demuestra que existen *quines* —programas que producen su propio código fuente—: garantía formal de que el MGT puede acceder a su descripción y reproducirla.

La **cibernética de segundo orden** de Heinz von Foerster (*Cybernetics of Cybernetics*, 1974; *Observing Systems*, 1981) ofrece el marco epistemológico para el auto-englobamiento del modelador en el modelo. La **autopoiesis** (Maturana-Varela 1973) modela auto-producción biológica, aunque hereda críticas de circularidad (M.G., *Review of Metaphysics* 35, 1981). George **Spencer-Brown** (*Laws of Form*, 1969) construye un cálculo simbólico mínimo a partir de la operación "let a distinction be drawn" y formaliza la autorreferencia como **re-entrada** —oscilación temporal entre niveles—; Luhmann la adoptó como base formal. La **paradoja de Russell** y la **teoría ramificada de tipos** de Whitehead-Russell (*Principia Mathematica*, 1910–13) son la opción anti-strange-loop por estratificación —el MGT, al admitir autorreferencia, se posiciona del lado de Lawvere/Hofstadter/Spencer-Brown, pero la teoría de tipos sigue siendo recordatorio de que la autorreferencia debe controlarse o reproducirá las paradojas—.

### 7.3 Homoiconicidad y reflexividad

**Lisp** (John McCarthy, 1958, *CACM* 1960) es el modelo histórico canónico: código y datos comparten representación como S-expressions. **El término "homoiconic" fue acuñado por Calvin N. Mooers** y L. Peter Deutsch ("TRAC, A Text-Handling Language", *Proceedings of ACM '65*, 1965, pp. 229–246) y popularizado por Alan Kay en su tesis doctoral (*The Reactive Engine*, 1969). **RDF / RDFS / OWL / SPARQL** (W3C, 1999–2012) es la pila tecnológica madura para tratar la propia estructura como datos: meta-vocabulario auto-descriptivo. Si el MGT ha de implementarse, RDF/OWL es su sustrato estándar.

**Brian Cantwell Smith** (PhD MIT 1982; *POPL* 1984) introduce la **reflexión procedural** y diseña **3-Lisp** con torre infinita de intérpretes meta-circulares y *reflective lambdas*; Pink/Purple (Amin & Rompf, 2018) colapsan la torre sin overhead. **Smalltalk** (Alan Kay, Dan Ingalls, Adele Goldberg, Xerox PARC, 1972–80) inaugura la reflexión orientada a objetos: todo es objeto, incluyendo clases. **Pattie Maes** (*OOPSLA '87*) establece la base teórica de los meta-objetos; **Kiczales, des Rivières y Bobrow** (*The Art of the Metaobject Protocol*, MIT Press 1991) especifican el **CLOS MOP**: la implementación del lenguaje deviene manipulable desde el lenguaje mismo.

**Tarski** ("Pojęcie prawdy w językach nauk dedukcyjnych", 1933; "The Semantic Conception of Truth", *Phil. and Phenomenological Research* 4, 1944) demuestra el teorema de **indefinibilidad**: ningún lenguaje formal suficientemente expresivo puede definir consistentemente su propio predicado de verdad; True_L sólo se define en un metalenguaje esencialmente más fuerte. **Es el límite negativo del MGT**: si pretende auto-aplicarse incluyendo predicados semánticos sobre sus propias descripciones, debe (a) renunciar a clausura semántica y aceptar jerarquía abierta de metaniveles, (b) tolerar inconsistencias controladas (paraconsistencia), o (c) restringir su autorreferencia a estructura sintáctica.

### 7.4 Escalabilidad y niveles de descripción

La **teoría general de sistemas** de Ludwig von Bertalanffy ("An Outline of General System Theory", *BJPS* 1, 1950; *General System Theory*, Braziller 1968) es el antecedente directo del proyecto de un modelo general aplicable a múltiples escalas. Pero también es la **principal advertencia**: fue acusada de pseudociencia, "exhortación a atender las cosas holísticamente", isomorfismos demasiado superficiales para tener poder explicativo. El MGT debe formalizar sus isomorfismos para no caer en la misma crítica.

**Herbert Simon** ("The Architecture of Complexity", *PAPS* 106, 1962) provee la justificación formal más rigurosa de la escalabilidad: los sistemas complejos tienden a ser **jerárquicos y casi-descomponibles** (*nearly decomposable*); enlaces intra-componente más fuertes que inter-componente permiten separar dinámicas rápidas (dentro) de lentas (entre). **Es la justificación más sólida de por qué el MGT puede operar a múltiples escalas casi-independientemente**.

Los **tres niveles de Marr** (*Vision*, 1982: computacional, algorítmico, implementacional) son la formulación más limpia y citada de descripción multinivel sin vaguedad —el MGT, especificado al nivel computacional, admite múltiples implementaciones algorítmicas y materiales—. Los **stances de Dennett** (*The Intentional Stance*, MIT 1987: físico, de diseño, intencional) ofrecen un esquema para no confundir niveles descriptivos. El **knowledge level de Newell** (*AI* 18, 1982) añade el nivel de los agentes intencionales, complementario a Dennett.

El **grupo de renormalización** de Wilson (*Phys. Rev. B* 4, 1971; Nobel 1982) es el modelo riguroso de física de cómo un mismo formalismo opera consistentemente a múltiples escalas, vinculando dinámica microscópica con observables macroscópicos —**el modelo a emular: especificar reglas de coarse-graining que conecten escalas explícitamente**—.

**Wilber** (*Sex, Ecology, Spirituality*, 1995) y AQAL son el ejemplo más visible de un proyecto meta-teórico de "todos los niveles" que la academia rigurosa ha rechazado mayoritariamente —cargado de espiritualidad New Age, panpsiquismo no argumentado, jerarquías evolutivas con apariencia de progreso moral, ausencia de formalización matemática—. **El MGT debe distinguirse explícitamente de Wilber** por (i) neutralidad metafísica, (ii) formalización categorial, (iii) falsabilidad u operacionalidad, (iv) modestia sobre alcance, (v) independencia de tradiciones espirituales específicas.

## 8. Mapa comparativo consolidado

La siguiente tabla maestra consolida los antecedentes identificados con su componente MGT correspondiente y tipo de aporte. Códigos de tipo: **P** = precedente directo, **C** = complemento estructural, **F** = formalización técnica, **R** = riesgo o advertencia.

| # | Concepto | Tradición | Siglo / Fecha | Autor / Promovente | Componente(s) MGT | Tipo |
|---|---|---|---|---|---|---|
| 1 | Ṛta | Vedismo | s. XV–X a.E.C. | Tradición védica anónima | Fondo | P |
| 2 | Brahman / Ātman | Upaniṣads | s. VIII–VI a.E.C. | Upaniṣadas (anónimas) | Fondo | P |
| 3 | Tat tvam asi | Chāndogya Upaniṣad 6.8.7 | s. VIII–VI a.E.C. | Uddālaka Āruṇi | Isología (soteriológica) | P |
| 4 | I Ching / Yi Jing | China Zhou | s. IX–V a.E.C. | Tradición Zhou; Diez Alas | Forma + Metamorfosis (sistema operacional) | P |
| 5 | Yin-Yang / qi | Cosmología china | s. IX a.E.C.–s. III a.E.C. | I Ching; Zou Yan | Isología (cosmológica); Fondo | P |
| 6 | Ápeiron | Presocrática | s. VI a.E.C. | Anaximandro | Fondo | P |
| 7 | Tao (Dao) | Taoísmo | s. VI–IV a.E.C. | Laozi (*Dao De Jing*) | Fondo + Metamorfosis (wu wei) | P |
| 8 | Logos | Presocrática | s. VI–V a.E.C. | Heráclito (DK B1, B50) | Fondo | P |
| 9 | Panta rhei | Presocrática | s. VI–V a.E.C. | Heráclito (atribución doxográfica) | Metamorfosis | P |
| 10 | Paradojas del movimiento | Eleática | s. V a.E.C. | Zenón de Elea | Metamorfosis (dialéctica negativa) | C |
| 11 | Ser único | Eleática | s. V a.E.C. | Parménides | Fondo (con asterisco) | C/R |
| 12 | Pratītyasamutpāda | Budismo temprano | s. V a.E.C. | Buda Śākyamuni | Fondo + Metamorfosis + Encadenamiento | P |
| 13 | Doce nidānas | Canon budista | s. V a.E.C. | *Saṃyutta Nikāya* 12 | Encadenamiento | P |
| 14 | Nous | Presocrática | s. V a.E.C. | Anaxágoras | Fin (con cautela) | P |
| 15 | Elenchus / dialéctica platónica | Antigua | s. V–IV a.E.C. | Sócrates / Platón | Metamorfosis | C |
| 16 | El Bien / El Uno / Khôra | Antigua | s. IV a.E.C. | Platón (*República*, *Timeo*) | Fondo | P |
| 17 | Tao radicalizado / qi | Taoísmo | s. IV–III a.E.C. | Zhuangzi | Fondo (escalable); Metamorfosis | P |
| 18 | Eidos / morphē | Antigua | s. IV a.E.C. | Aristóteles (*Met.* Z) | Forma | P |
| 19 | Causa final / telos | Antigua | s. IV a.E.C. | Aristóteles (*Física* II) | Fin | P |
| 20 | Entelécheia | Antigua | s. IV a.E.C. | Aristóteles (*De Anima*) | Forma + Fin | P |
| 21 | Logos / providencia estoica | Estoa antigua | s. III a.E.C. | Zenón de Citio, Crisipo | Fin (cósmica fuerte) | R |
| 22 | Igualdad "=" | Matemática | 1557 | Robert Recorde | Isología (primitiva) | C |
| 23 | Śūnyatā | Madhyamaka | s. II–III E.C. | Nāgārjuna (*MMK*) | Fondo (paradójico) | P |
| 24 | El Uno emanacionista | Neoplatonismo | s. III E.C. | Plotino (*Enéadas*) | Fondo | P |
| 25 | Ālaya-vijñāna / Cittamātra | Yogācāra | s. IV–V E.C. | Asaṅga, Vasubandhu | Fondo (informacional) | P |
| 26 | Tabula Smaragdina | Hermetismo | s. VIII–X (versiones árabes) | Ps.-Hermes; *Sirr al-Khalīqa* | Isología (vertical) | P |
| 27 | Brahman nirguṇa / Advaita | Vedānta | s. VIII–IX E.C. | Adi Śaṅkara | Fondo (escalable) | P |
| 28 | Hilemorfismo | Escolástica | s. XIII | Tomás de Aquino | Forma (dualismo *sui generis*) | C/R |
| 29 | Pratyabhijñā / Spanda | Shaivismo Cachemir | s. X–XI | Abhinavagupta, Utpaladeva | Fondo (vibrátil) | P |
| 30 | Sephirot / Ein Sof | Cábala | s. XIII | Moisés de León (*Zohar*) | Fondo + Isología (correspondencias) | C |
| 31 | Ungrund | Mística cristiana | s. XVII | Jakob Böhme | Fondo (pre-ontológico) | P |
| 32 | Rechazo de causas finales | Modernidad temprana | 1620 | Francis Bacon (*Novum Organum*) | Fin (rechazo histórico) | R |
| 33 | Rechazo de causas finales | Modernidad temprana | 1644 | Descartes (*Principia*) | Fin (rechazo histórico) | R |
| 34 | Deus sive Natura | Racionalismo | 1677 | Spinoza (*Ethica*) | Fondo (monismo inmanente) | P |
| 35 | Conatus | Racionalismo | 1677 | Spinoza (*Ethica* III) | Fin (inmanente) | P |
| 36 | PRS / mejor mundo posible | Racionalismo | 1710–14 | Leibniz (*Monadología*) | Fin (causalidad doble) | C/R |
| 37 | Crítica del Juicio / Naturzweck | Idealismo crítico | 1790 | Kant | Fin (regulativo) | P |
| 38 | Metamorfosis / Urpflanze | Naturphilosophie | 1790 | Goethe | Forma (tipo intuido) | P |
| 39 | Cadena causal / Markov | Probabilidad | 1906 | A. A. Markov | Encadenamiento (caso degenerado) | F |
| 40 | Identidad Absoluta | Idealismo alemán | 1801 | Schelling | Fondo | P |
| 41 | Geist / Werden | Idealismo alemán | 1807–12 | Hegel (*Phän.*, *WdL*) | Fondo + Metamorfosis (devenir) | P |
| 42 | Voluntad ciega | Postidealismo | 1818 | Schopenhauer | Fin (sin telos) | C |
| 43 | Geist en la Historia | Idealismo alemán | 1837 | Hegel (Lecciones póstumas) | Fin (cósmica fuerte) | R |
| 44 | Materialismo dialéctico | Marxismo | 1845–78 | Marx, Engels | Metamorfosis (inmanente) | C |
| 45 | Milieu intérieur | Fisiología | 1865 | Claude Bernard | Fin (homeostasis) | P |
| 46 | Voluntad de poder | Postidealismo | 1883–88 | Nietzsche (con cautela editorial) | Fin (dirección sin destino) | C |
| 47 | Begriffsschrift / composición | Lógica | 1879 | Frege | Encadenamiento | F |
| 48 | Homología / analogía | Anatomía | 1843 | Richard Owen | Isología (tipología biológica) | P |
| 49 | Significante / significado | Lingüística | 1916 | Saussure (*CLG*) | Isología (semiótica) | P |
| 50 | Semiosis triádica | Pragmatismo | s. XIX–XX (póstumo 1931–58) | Charles S. Peirce | Isología (sin interpretante) | P |
| 51 | Monismo neutral | Empirismo radical | 1904; 1921 | William James; Bertrand Russell | Fondo (funcional) | P |
| 52 | Sociedades de actual occasions | Filosofía de proceso | 1929 | Whitehead (*PR*) | Forma (NO actual occasion) | P |
| 53 | Concrescencia | Filosofía de proceso | 1929 | Whitehead | Metamorfosis | P |
| 54 | Subjective aim | Filosofía de proceso | 1929 | Whitehead | Fin | P |
| 55 | Prehensión | Filosofía de proceso | 1929 | Whitehead | Isología (con diferencia: acto vs. artefacto) | C/R |
| 56 | Objetos eternos | Filosofía de proceso | 1929 | Whitehead | Isología (mediadora) | C |
| 57 | Élan vital / durée | Vitalismo proc. | 1907 | Bergson | Metamorfosis | C |
| 58 | Entelequia neovitalista | Embriología | 1908 | Hans Driesch | Fin (mal uso reificante) | R |
| 59 | Ser-en-el-mundo / Sorge | Fenomenología | 1927 | Heidegger (*S\&Z*) | Fondo (mundano) + Fin (proyectivo) | P |
| 60 | Gestalt / Prägnanz | Psicología | c. 1912 | Wertheimer, Köhler, Koffka | Forma (totalidad emergente) | P |
| 61 | Vacío cuántico | QFT | 1927 | Dirac; Casimir 1948 | Fondo (físico análogo) | C |
| 62 | Theorem de Noether | Física matemática | 1918 | Emmy Noether | Isología (física estructural) | F |
| 63 | Princ. Mathematica / tipos | Logicismo | 1910–13 | Whitehead, Russell | Recursividad (vía estratificación) | F/R |
| 64 | Incompletitud | Lógica | 1931 | Gödel | Recursividad / Autorreferencia | F/R |
| 65 | Indefinibilidad de la verdad | Lógica | 1933/1944 | Tarski | Homoiconicidad (límite) | F/R |
| 66 | Lambda cálculo / combinador Y | Lógica computacional | 1932–36 | Church; Curry | Encadenamiento + Recursividad | F |
| 67 | μ-recursión / Kleene | Computabilidad | 1936–38 | Kleene | Recursividad (quines) | F |
| 68 | Curry-Howard correspondence | Lógica/computación | 1934 / 1969 | Curry; Howard | Isología (paradigmática) | P/F |
| 69 | Bourbaki / estructura | Matemática | 1939+ | Colectivo Bourbaki | Forma (esquema) | F |
| 70 | Categorías / objetos / morfismos | Matemática | 1945 | Eilenberg, Mac Lane | Forma + Metamorfosis + Encadenamiento | F |
| 71 | Homeostasis | Fisiología | 1932 | Walter Cannon | Fin (regulación) | P |
| 72 | Behavior, Purpose, Teleology | Cibernética | 1943 | Rosenblueth, Wiener, Bigelow | Fin (feedback) | P/F |
| 73 | Cybernetics | Cibernética | 1948 | Norbert Wiener | Metamorfosis + Fin | P/F |
| 74 | Lema de Yoneda | Cat. teoría | 1954 | Nobuo Yoneda | Isología (identidad relacional) | F |
| 75 | Functores adjuntos | Cat. teoría | 1958; 1969 | D. M. Kan; F. W. Lawvere | Isología (asimetría direccional) | F |
| 76 | Teleonomía | Biología filos. | 1958; 1961–74 | Pittendrigh; Mayr | Fin (programa codificado) | P |
| 77 | Lisp / S-expressions | LP funcional | 1958–60 | John McCarthy | Homoiconicidad | F |
| 78 | Estructuralismo / homologías | Antropología | 1958 | Lévi-Strauss | Isología (cultural) | C |
| 79 | Individuación / metaestabilidad | Filosofía técnica | 1958/1964 | Gilbert Simondon | Metamorfosis + Forma (anti-hilemorfismo) | P |
| 80 | Desing for a Brain / Ultraestabilidad | Cibernética | 1952 | W. Ross Ashby | Metamorfosis (regulación) | P/F |
| 81 | Variedad requerida | Cibernética | 1956 | W. Ross Ashby | Metamorfosis (capacidad de agente) | F |
| 82 | Architecture of Complexity | Sistemas | 1962 | Herbert Simon | Escalabilidad (casi-descomponibilidad) | F |
| 83 | Redes de Petri | Computación | 1962 | Carl Adam Petri | Forma + Metamorfosis (concurrencia) | F |
| 84 | TRAC / homoiconic (acuñación) | LP | 1965 | Calvin Mooers; L. P. Deutsch | Homoiconicidad (origen del término) | F |
| 85 | Holón | Sistemas | 1967 | Arthur Koestler | Recursividad / Escalabilidad | C |
| 86 | General System Theory | Sistemas | 1968 | Bertalanffy | Escalabilidad (riesgo de vaguedad) | C/R |
| 87 | Cálculo de situaciones | IA / lógica | 1969 | McCarthy, Hayes | Metamorfosis (con agente) | F |
| 88 | Laws of Form / re-entrada | Lógica simbólica | 1969 | Spencer-Brown | Recursividad (autorreferencia) | F |
| 89 | Punto fijo de Lawvere | Cat. teoría | 1969 | F. William Lawvere | Recursividad (unificador formal) | F |
| 90 | Redes de spin | LQG | 1971 | Roger Penrose | Fondo (físico análogo) | C |
| 91 | Renormalization Group | Física | 1971 | Kenneth G. Wilson (Nobel 1982) | Escalabilidad (multi-escala riguroso) | F |
| 92 | Stabilité et morphogénèse | Topología | 1972 | René Thom | Forma (atractores, catástrofes) | F |
| 93 | Smalltalk / reflexión OO | LP | 1972–80 | Alan Kay et al. | Homoiconicidad (reflexión) | F |
| 94 | Type Theory MLTT | Fundamentos | 1972 | Per Martin-Löf | Forma (tipo intuicionista) | F |
| 95 | De máquinas y seres vivos | Biología sistémica | 1973 | Maturana, Varela | Metamorfosis (autopoiesis) + Fin | P/F |
| 96 | Cibernética de segundo orden | Cibernética | 1974 | Heinz von Foerster | Recursividad / Autorreferencia | C/F |
| 97 | Análisis funcional | Filos. analítica | 1973–84 | Wright, Cummins, Millikan | Fin (función biológica) | F |
| 98 | Estructuras disipativas | Termodinámica | 1977 (Nobel) | Ilya Prigogine | Metamorfosis (bifurcación) | P/F |
| 99 | GEB / strange loops | Ciencia cognitiva | 1979 | Douglas Hofstadter | Recursividad / Autorreferencia | C |
| 100 | Implicate order | Física filos. | 1980 | David Bohm | Fondo (holomovimiento) | C |
| 101 | Metáfora conceptual | Lingüística cog. | 1980 | Lakoff & Johnson | Isología (cognitiva) | C |
| 102 | Bisimulación | Concurrencia | 1981 | David Park; Milner | Isología (comportamental) | F |
| 103 | Three levels of vision | Ciencia cognitiva | 1982 | David Marr | Escalabilidad (multi-nivel) | F |
| 104 | Knowledge level | IA | 1982 | Allen Newell | Escalabilidad + Isología epistémica | F |
| 105 | 3-Lisp / reflexión procedural | LP | 1982/1984 | Brian Cantwell Smith | Homoiconicidad (torre meta-circular) | F |
| 106 | ASM / Evolving Algebras | Computación | 1985–95 | Yuri Gurevich | Metamorfosis (estado-actualización) | F |
| 107 | Cálculo de eventos | IA / lógica | 1986 | Kowalski, Sergot | Metamorfosis (eventos reificados) | F |
| 108 | The Intentional Stance | Filos. mente | 1987 | Daniel Dennett | Escalabilidad (stances) | C |
| 109 | Causal set theory | Gravedad cuántica | 1987 | Bombelli, Lee, Meyer, Sorkin | Fondo (orden causal) | C |
| 110 | It from Bit | Física filos. | 1989 | John A. Wheeler | Fondo (informacional) | P |
| 111 | LQG / Loop spaces | Gravedad cuántica | 1990 | Rovelli, Smolin | Fondo (combinatorio) | C |
| 112 | CLOS Metaobject Protocol | LP / reflexión | 1991 | Kiczales, des Rivières, Bobrow | Homoiconicidad | F |
| 113 | Institutions | Especificación | 1992 | Goguen, Burstall | Isología (entre lógicas) | F |
| 114 | Triple Graph Grammars | MDE | 1994 | Andy Schürr | **Isología (precedente técnico más cercano)** | F |
| 115 | Sex, Ecology, Spirituality / AQAL | Integral | 1995 | Ken Wilber | Escalabilidad (riesgo) | R |
| 116 | Russell-Norvig / utility | IA | 1995ss. | Russell & Norvig | Fin (agencial) | F |
| 117 | AdS/CFT (conjetura) | Física teórica | 1997 | Juan Maldacena | Isología (dualidad física) | C |
| 118 | Reinforcement Learning | IA | 1998 / 2018 | Sutton & Barto | Fin (reward function) | F |
| 119 | Workflow Patterns | BPM | 2003 | van der Aalst et al. | Encadenamiento | F |
| 120 | Conceptual Blending | Lingüística cog. | 2002 | Fauconnier & Turner | Isología (blending) | C |
| 121 | OWL / SKOS | Web semántica | 2004 / 2009 | W3C | Isología (sameAs, exactMatch) | F |
| 122 | Free Energy Principle | Neurociencia | 2010 | Karl Friston | Fin (variacional) + Metamorfosis | F |
| 123 | R2RML / OBDA / Ontop | Web semántica | 2012+ | Calvanese et al.; W3C | Isología (mappings industriales) | F |
| 124 | Constructor Theory | Física filos. | 2013–15 | Deutsch, Marletto | Metamorfosis (tareas) | F |
| 125 | Univalent Foundations / HoTT | Fundamentos | 2009/2013 | Vladimir Voevodsky | Isología (univalencia) + Forma (tipos) | F |
| 126 | ER = EPR (conjetura) | Física teórica | 2013 | Maldacena & Susskind | Fondo (entrelazamiento) | C |
| 127 | I Am a Strange Loop | Ciencia cognitiva | 2007 | Hofstadter | Recursividad / Autorreferencia | C |
| 128 | Wolfram Physics Project | Física computacional | 2020 | Stephen Wolfram et al. | Fondo (hipergrafos; cautela) | C/R |
| 129 | RDF-star | Web semántica | 2021+ | W3C CG/WG | Homoiconicidad + Isología (reificación) | F |
| 130 | Evolution "On Purpose" | Biología filos. | 2023 | Corning, Kauffman, Noble eds. | Fin (teleonomía extendida) | C |

## 9. Posicionamiento honesto del MGT

El MGT puede ahora situarse con precisión epistémica en este paisaje. **Lo que hereda conscientemente** son: (i) la concepción no-dualista del Fondo de Vedānta, taoísmo y madhyamaka, refinada por Spinoza y el monismo neutral; (ii) la doctrina aristotélica de las cuatro causas, depurada de su cosmos jerárquico; (iii) la ontología procesual whiteheadiana, con la corrección granular societies/occasions; (iv) la teleología naturalizada de Spinoza-Kant-Wiener-Mayr-Friston; (v) el aparato categorial de Eilenberg-Mac Lane y Lawvere como lengua materna formal; (vi) la pila tecnológica de la web semántica (RDF/OWL/SPARQL) como capa de implementación.

**Lo que no inventa pero integra de forma original**: la conjunción —no antes consumada en ningún antecedente individual— entre profundidad ontológica de Whitehead/pratītyasamutpāda, formalismo categorial de Lawvere, arquitectura técnica de TGG/OBDA, y teleología matemática de FEP. Esta integración es genuinamente sintética: no es eclecticismo, porque cada pieza fue elegida para llenar una carencia específica de las demás.

**Lo que propone como genuinamente nuevo** se reduce a tres puntos articulados: (1) la **arquitectura septenaria** Fondo–Forma–Isología–Metamorfosis–Isología–Forma–Fin como gramática unificada con composición cerrada; (2) la **reificación de la Isología como componente estructural obligatorio** con asimetría ontológica Forma/Metamorfosis y simetría procesual Inicial/Final, que combina ambición ontológica y tractabilidad computacional —combinación que ningún antecedente individual realiza—; (3) el **Fondo escalable explícito** —que el mismo concepto opere desde Brahman hasta los ingredientes de un restaurante sin equivocidad—, generalización del modelo zhuangziano-pratītyasamutpāda articulada formalmente.

**Los riesgos heredados** son cuatro y deben enfrentarse explícitamente. **Whitehead resistió la formalización un siglo**: la riqueza ontológica de *Process and Reality* puede inspirar al MGT pero no salvarlo de la exigencia formal contemporánea; el MGT debe formalizar lo que Whitehead se negó a formalizar, sin perder la sensibilidad procesual. **Bertalanffy fue acusado de vaguedad infalsificable**: la salida es operacionalización explícita, formalización categorial vía Lawvere, predicciones diferenciales, casos negativos, e implementación en RDF/OWL como test de coherencia. **Wilber es ampliamente desestimado**: el MGT debe distinguirse por neutralidad metafísica, formalización matemática, falsabilidad operacional, modestia sobre alcance e independencia de tradiciones espirituales específicas. **Driesch reificó la teleología en entelequia**: el Fin debe permanecer como componente estructural funcional, no como sustancia o fuerza adicional. Adicionalmente, **Tarski advierte un límite formal**: la auto-descripción semántica completa es imposible para sistemas consistentes lo bastante expresivos; la homoiconicidad universal del MGT debe entenderse como propiedad sintáctica local de implementación, no como axioma metafísico.

## 10. Conclusión: el nicho del MGT

El MGT ocupa un lugar vacante en el paisaje intelectual: **la intersección exacta de filosofía de proceso + teoría de categorías + ontologías aplicadas + tradiciones no-dualistas + vocación computacional**. Cada uno de los cinco vértices ha sido visitado intensamente por separado —Whitehead y Hartshorne en el primero, Lawvere y Eilenberg-Mac Lane en el segundo, Calvanese y la comunidad W3C en el tercero, milenios de Vedānta-taoísmo-madhyamaka en el cuarto, McCarthy y Smith en el quinto—. Pero **la conjunción de los cinco en una arquitectura coherente y operacional no había sido propuesta**. El MGT es, en este sentido, un **strange loop histórico**: tras dos milenios y medio de pensamiento sobre el cambio, una propuesta que se aplica a sí misma puede describir su propio origen porque nace de la convergencia que lo hace posible.

La genealogía honesta del MGT es plural y sobria. **Si Aristóteles aporta la estructura cuádruple de la causalidad y el telos inmanente, Whitehead aporta la procesualidad cosmológica y la concrescencia, el pratītyasamutpāda aporta el Fondo relacional escalable, Spinoza-Kant-Friston aportan la teleología naturalizada, Schürr aporta la arquitectura span de la Isología, y Lawvere aporta los axiomas categoriales del punto fijo, entonces el MGT puede leerse como punto fijo donde estas seis líneas convergen sin que ninguna anule a las demás**. Esta convergencia no estaba garantizada: requería que las tradiciones orientales, la metafísica del proceso, la lógica categorial y la web semántica devinieran simultáneamente disponibles —situación históricamente inédita y específica del primer cuarto del siglo XXI—.

La **apertura hacia la versión 2** debe respetar tres compromisos: (i) **rigor formal categorial** que blinde al MGT contra las críticas de vaguedad bertalanffyana; (ii) **falsabilidad operacional** mediante la especificación de casos negativos —qué *no* contaría como instancia MGT—; (iii) **modestia metafísica** que distinga al MGT de los proyectos meta-teóricos rechazados (Wilber, Driesch). Si estos compromisos se honran, el MGT puede aspirar a algo modesto pero real: ser, no la teoría última del cambio, sino **una gramática suficiente, computable y honesta del cambio, capaz de articular —sin colapsarlas— las múltiples escalas, modalidades y tradiciones bajo las cuales los seres humanos hemos pensado, durante veinticinco siglos, qué significa que algo se transforme**.

El nicho del MGT no es triunfal. Es preciso: el lugar donde la prehensión deviene Isología sin perder cosmología, donde el conatus deviene Fin sin perder inmanencia, donde Brahman deviene Fondo sin perder lo cotidiano, y donde RDF deviene metafísica sin perder operatividad. Este lugar estaba vacío. El MGT propone habitarlo.