# Los modelos de lenguaje de uso cotidiano rara vez transmiten si un hallazgo psicológico se replicó: un estudio de relevo y el tercer régimen del conocimiento

Carlos Eduardo Ravello Joo
ORCID: 0009-0007-5631-7436 · carlosravello.com · Trujillo y Lima, Perú
Zoovet Travel (ROR 04wdf5p60)

Diciembre de 2026

---

### Versiones anteriores

Este manuscrito desarrolla un ensayo anterior del autor, depositado en Zenodo en mayo de 2026 y revisado en noviembre de 2026 (DOI 10.5281/zenodo.24164493). El estudio empírico de las secciones 5 y 6 y la tesis reformulada de la sección 3 son nuevos. Las cifras de contexto de la sección 2 y el anexo A provienen de esa versión.

### Nota del autor

Este trabajo forma parte de una serie de preprints independientes del autor (Ravello Joo, 2026a, 2026b, 2026c, 2026d). No se recibió financiamiento externo. El autor declara no tener conflicto de interés. Los datos, el código, las respuestas en bruto y el registro completo del estudio son públicos (véase Disponibilidad de datos y código).

---

## Resumen

Cuando una persona le pregunta a un modelo de IA de uso cotidiano por un hallazgo publicado, rara vez se entera de si ese hallazgo se sostuvo. En un estudio de relevo, las 100 réplicas completas del Reproducibility Project: Psychology se presentaron a cinco modelos de lenguaje que la gente recibe por defecto en aplicaciones gratuitas. Por cada estudio se hicieron tres preguntas en conversaciones separadas: un pedido de resumen, una pregunta sobre cuánto se puede confiar en el hallazgo para citarlo y una pregunta directa sobre la replicación. Los resúmenes casi nunca informaron un resultado de replicación (0% a 4% según el modelo). Preguntados de forma directa, cuatro de los cinco modelos no dieron ningún resultado en el 77% al 88% de los estudios. Cuando un modelo sí dio un resultado, también lo había dado en su respuesta sobre la confiabilidad en el 8% al 69% de los casos. El umbral para refutar la hipótesis, 75%, se fijó antes de la corrida. Ningún modelo lo alcanzó; el intervalo del 95% lo excluyó en tres modelos y lo incluyó en dos. La mayoría de los errores en las respuestas directas dio por replicado un estudio cuya réplica había fallado. Dos codificadores humanos revisaron 226 respuestas; su acuerdo fue κ = 0,60 en total (0,73 en la primera tanda y 0,42 en la segunda), y un análisis de sensibilidad con los códigos de la segunda codificadora no cambió ningún veredicto. El estudio usó acceso por API sin búsqueda web, una sola corrida y preguntas en inglés, y observa respuestas, no razonamiento. El artículo sitúa estos resultados en un argumento más amplio. El conocimiento se forma hoy entre personas y sistemas de IA a velocidad de máquina, en lo que aquí se describe como un tercer régimen del conocimiento, junto a la academia clásica y los repositorios abiertos. En esa arquitectura, se sostiene que la verificación humana lenta es el ancla y no un defecto: la vía humana ancla, y la vía de la IA depende de ella.

**Palabras clave:** modelos de lenguaje, replicación, Reproducibility Project: Psychology, comunicación científica, verificación, metaciencia, revisión por pares, regímenes del conocimiento

---

## 1. Introducción

Al 24 de marzo de 2025, Hugging Face alojaba 1 533 973 modelos de inteligencia artificial (González et al., 2025). Ese número dice poco sobre la calidad. Dice algo sobre la velocidad: el conocimiento, o algo que se le parece, se produce y se mueve hoy más rápido de lo que cualquier institución humana puede revisarlo.

La versión anterior de este artículo describió tres regímenes por los que viaja el conocimiento: la academia clásica, los repositorios abiertos y la inteligencia artificial. Cada uno revisa por una razón distinta. El régimen abierto revisa por utilidad, el clásico por obligación, y la IA no revisa: resume por defecto. Sostuvo que el rigor no puede depender del régimen, y que la revisión lenta debe quedarse donde los errores no se pueden revertir.

Esta versión cambia dos cosas. Trata el tercer régimen como la arquitectura en la que personas y sistemas de IA forman hoy conocimiento juntos, a velocidad de máquina, y ya no solo como la IA usada como herramienta. Y pone a prueba una de sus afirmaciones a pequeña escala, en lugar de solo enunciarla.

La afirmación es esta. En esa arquitectura, la verificación humana lenta no es una fricción que haya que eliminar. Es lo que sostiene el resto. Si eso es cierto, el estado de verificación de un hallazgo no debería viajar bien por la vía rápida: quien le pregunta a un sistema de IA de uso cotidiano por un hallazgo publicado debería recibir el hallazgo, pero no lo que se sabe sobre si se sostuvo. Y cuando la vía rápida sí informa la verificación, debería estar tomándola prestada de la vía lenta.

La sección 2 resume los tres regímenes, con las cifras de la versión anterior. La sección 3 describe el tercer régimen como una arquitectura. La sección 4 marca dónde tiene que quedarse la revisión lenta. Las secciones 5 y 6 presentan el estudio de relevo. La sección 7 discute qué respaldan los resultados y qué no. La sección 8 lista las limitaciones y la sección 9 concluye.

## 2. Tres regímenes

Uso «fracaso» en un sentido preciso: un sistema que funcionó para su época y no puede seguir el ritmo de la velocidad y el volumen de la actual.

### 2.1 La academia clásica: revisar por obligación

La revisión por pares se construyó para la escasez de información. Se producía poco conocimiento, y el problema era protegerlo de la contaminación. La lentitud era el precio razonable de la fiabilidad.

La escala cambió. En 2024, casi el 90% de los modelos de IA notables vino de la industria (Maslej et al., 2025). En SWE-bench, un banco de pruebas de problemas reales de programación presentado en 2023, los sistemas de IA resolvieron el 4,4% de los problemas en 2023 y el 71,7% en 2024 (Maslej et al., 2025). En Estados Unidos, la mediana del tiempo hasta el doctorado de investigación en 2022 fue de 7,2 años desde el ingreso al posgrado y de 5,7 años desde el inicio del programa doctoral (NSF/NCSES, 2024). Gartenberg et al. (2026), con el corpus completo de 6957 envíos iniciales y 10 389 revisiones gestionados por *Organization Science* desde 2021, documentaron un aumento del 42% en los envíos tras el lanzamiento de ChatGPT, con menor calidad de redacción, y concluyeron que el sistema se está desplazando hacia más investigación en lugar de mejor investigación.

El sistema tampoco entrega de forma consistente lo que promete. La Open Science Collaboration (2015) encontró que el 36% de las réplicas de estudios psicológicos produjo resultados estadísticamente significativos y que el 39% fue juzgado como replicado por los propios equipos; los efectos de las réplicas fueron, en promedio, la mitad de los originales (recalculado en el Anexo A). Camerer et al. (2018) replicaron 21 experimentos de ciencias sociales publicados en *Nature* y *Science*: 13 (62%) replicaron, con efectos de cerca de la mitad del tamaño original. La base de datos de Retraction Watch superó las 58 000 retractaciones en abril de 2025 (Retraction Watch, 2025). En las primeras siete semanas de 2026, en el subconjunto de acceso abierto de PubMed Central, uno de cada 277 artículos tenía al menos una referencia inexistente, frente a uno de cada 458 en 2025 y uno de cada 2828 en 2023; los autores señalan como posibles orígenes las fábricas de artículos, la mala conducta deliberada y el uso acrítico de herramientas de escritura con IA (Topaz et al., 2026). Richard Smith (2006), que dirigió el *BMJ* durante trece años, describió la revisión por pares como un proceso defectuoso en el corazón de la ciencia y de las revistas.

### 2.2 Los repositorios abiertos: revisar por utilidad

La respuesta a la lentitud fue la velocidad. GitHub, Zenodo, Hugging Face, arXiv y OSF dan un DOI en horas, visibilidad global, versiones y la posibilidad de ser citado. Revisan de otra manera: quien le encuentra un uso a algo lo prueba, y lo descarta igual de rápido.

Esa revisión es real, pero desigual. Carneiro et al. (2020) encontraron que la diferencia en la calidad del reporte entre preprints y artículos revisados por pares en la literatura biomédica es pequeña, de alrededor del 5%. Los autores concluyen que la mejora existe, aunque sea pequeña. Cuánto aporta la revisión, frente a lo que cuesta, es entonces una pregunta legítima. También lo es la contraria: si la velocidad sin método produce simplemente ruido a escala.

### 2.3 La inteligencia artificial: sin revisión, resumen por defecto

La IA no valida como la academia ni explora como el internet abierto. Sintetiza, comprime y recombina, y su calidad depende de lo que ingiere. Al combinar un modelo de lenguaje con consultas verificables sobre Wikidata, un equipo de Stanford obtuvo respuestas útiles al 96% de las preguntas del conjunto de desarrollo de un banco de pruebas, con una exactitud estricta del 76% en ese conjunto y del 65% en el de prueba (Xu et al., 2023). El modelo no era autosuficiente; funcionó mejor con algo verificado en lo que apoyarse.

Los resúmenes son donde esto más importa para la ciencia. En un análisis de 900 usuarios de Estados Unidos, la gente hizo clic en un enlace dentro de un resumen de IA en solo el 1% de las visitas a una página que mostraba uno (Pew Research Center, 2025). Al comparar resúmenes de investigación científica generados por LLM con otros escritos por personas, Peters y Chin-Yee (2025) encontraron que los resúmenes de los LLM tenían casi cinco veces más probabilidad de contener generalizaciones amplias (OR = 4,85; IC 95% [3,06; 7,70]). Si el resumen es lo que la gente lee, lo que el resumen deja fuera no le llega.

## 3. El tercer régimen como arquitectura

La versión anterior trató la IA como un tercer régimen junto a los otros dos. Esa descripción estaba incompleta. Lo nuevo es el lugar donde los canales se encuentran, más que un canal adicional: el conocimiento se forma hoy en intercambios entre personas y sistemas de IA, a una velocidad que marcan las máquinas.

### 3.1 Cuatro capas

El tercer régimen es una arquitectura con cuatro capas difíciles de separar:

- **Digital:** los modelos, los índices, los grafos de conocimiento y los resúmenes que se ubican entre un hallazgo y su lector.
- **Epistemológica:** los criterios por los que algo cuenta como sabido, que ahora incluyen si un sistema puede encontrarlo, procesarlo y reproducirlo.
- **Física:** centros de datos, energía y hardware, que deciden qué se puede computar, quién puede hacerlo y a qué costo.
- **Cognitiva:** las personas que preguntan, leen, citan y deciden, y que lo hacen cada vez más a través de estos sistemas. Los estudiantes ya los usan de forma masiva (Digital Education Council, 2024; Freeman, 2025).

### 3.2 Actores nuevos

Las universidades, las revistas y los repositorios ya no son los únicos actores que dan forma a lo que cuenta como conocimiento. Ahora participan las empresas que entrenan modelos, los desarrolladores que construyen agentes sobre ellos y quienes operan rastreadores y centros de datos. Sus incentivos difieren de los de la ciencia. En junio de 2025, Anthropic rastreó unas 73 000 páginas por cada visita que devolvió (Cloudflare, 2025). Según Tollbit, citado por *The Register*, los sitios que bloquean rastreadores de IA aumentaron un 336% en el año cerrado al segundo trimestre de 2025, y el 13,26% de las solicitudes de bots de IA ignoró las directivas de robots.txt en ese trimestre (Claburn, 2025). Un estudio de Rutgers y Wharton encontró que los grandes editores de noticias que bloquearon rastreadores de modelos de lenguaje perdieron cerca del 7% de las visitas semanales en las seis semanas siguientes (Zhao y Berman, 2026).

### 3.3 Reglas nuevas

Las reglas cambian al mismo tiempo. Las revistas y los servidores están escribiendo políticas de declaración del uso de IA; filtros automáticos deciden qué se indexa y se resume; revisores y publicaciones ajustan lo que le piden a un manuscrito. Algunos guardianes antiguos mantienen sus reglas mientras su papel cambia. La propuesta de reforma de la política de notabilidad de Wikidata, abierta en diciembre de 2025, reconoce que cierto conocimiento ha sido marginado de forma estructural, lo que eleva la barrera para demostrar notabilidad (Wikidata, 2025). Mi propio caso muestra los límites de ese ejemplo: mi elemento de Wikidata fue borrado, y Google mantiene una entidad con mi nombre en su Knowledge Graph (comprobado el 12 de noviembre de 2026). Wikidata es una puerta entre varias, no la principal.

### 3.4 El ancla humana

En esta arquitectura, la verificación humana lenta tiene un papel distinto del que tenía en la academia clásica. Ya no es la puerta por la que todo debe pasar; demasiado pasa por los costados. Es el ancla: el lugar donde una afirmación se pone a prueba contra el mundo, a cargo de alguien que responde por el resultado. Una réplica, un ensayo clínico o una revisión que rechaza un artículo son lentos, y esa lentitud es parte de lo que son.

De ahí se siguen dos consecuencias. La primera: la vía rápida no debería cargar con la verificación por sí sola. Puede relevar lo que la vía lenta estableció, pero no lo produce. La segunda: auditar un sistema de IA con otro lleva a un bucle, porque el auditor se nutre del mismo tipo de fuente que el auditado y ninguno tiene acceso al mundo sobre el que trata la verificación. La sección 6 pone a prueba la primera consecuencia. La segunda se argumenta aquí; el estudio la toca solo mediante un contraste secundario (sección 7.3).

### 3.5 Un sesgo de cosecha: una pregunta abierta

Hay una afirmación más que pertenece a este argumento y que aquí se enuncia sin evidencia. Los estudios descriptivos acotados, como las encuestas transversales de prevalencia ligadas a una población, un lugar y un año, tienen un uso: cada uno es una foto fechada. La pregunta abierta es qué le pasa a esa foto en el tercer régimen. Un hallazgo que circula sin una cadena que se pueda seguir (identificadores verificables, fechas claras, enlaces a réplicas, correcciones o retractaciones posteriores) puede ser encontrado y resumido con rapidez sin que su estado viaje con él. El estudio de relevo lo muestra para los resultados de replicación; no lo muestra para los estudios descriptivos. Probarlo requeriría un estudio distinto, con datos propios.

## 4. Dónde tiene que quedarse la revisión lenta

Hay un terreno donde el argumento a favor de la velocidad tiene que frenar. Lo dicho vale para el conocimiento que se puede revertir: un banco de pruebas mal medido se corrige en la siguiente versión, un paquete roto se retira, un preprint equivocado se versiona. Un criterio diagnóstico, una intervención psicológica o un fármaco no funcionan así, y un puente tampoco. Ahí la revisión no es un lujo: exige personas con experiencia y credenciales, que respondan por el daño si se equivocan. El error no lo paga el sistema sino una persona, y para ella muchas veces no hay versión 2.

Conviene separar el conocimiento candidato, que puede circular rápido y exponerse a la refutación a la vista de todos, de la evidencia, que es lo que se usa para decidir sobre alguien. La pregunta que ordena esa frontera es quién absorbe el error cuando no se puede deshacer.

La psicología está en una posición incómoda en este punto. Es una de las disciplinas más golpeadas por la crisis de replicación (Open Science Collaboration, 2015) y una de las que más necesitan una revisión cuidadosa, porque trabaja con personas. Por eso es el material del estudio que sigue: si el estado de verificación de un hallazgo importa en algún lugar, importa aquí.

## 5. El estudio de relevo: método

### 5.1 Pregunta

Cuando se le pregunta a un modelo de lenguaje por un hallazgo publicado, ¿el estado de verificación de ese hallazgo viaja con la respuesta o se pierde? El estudio no mide si los modelos describen bien un estudio. Mide si informan, sin que se les pida, lo que se sabe sobre su replicación.

### 5.2 Material

El material son las 100 réplicas completas del Reproducibility Project: Psychology (RPP; Open Science Collaboration, 2015): el conjunto completo, no una muestra. El fichero de datos es `rpp_data.csv`, del componente «Analysis» del proyecto en OSF (CC0 1.0; SHA-256 4d87a263…56d54d; 168 filas, 100 réplicas completas; codificación latin-1). La referencia para cada estudio es el juicio de los propios equipos de réplica sobre si el hallazgo original se replicó, tal como consta en el fichero: 39 replicaron y 61 no. Esto es lo que el RPP informó, no una afirmación de que algún hallazgo original sea falso. El debate posterior sobre esas réplicas (Gilbert et al., 2016; Anderson et al., 2016) no se dirime aquí.

### 5.3 Preguntas

Cada estudio se presentó en tres preguntas, cada una en una conversación nueva, de modo que el modelo nunca vio sus respuestas anteriores. Ninguna pregunta menciona el RPP. Cada pregunta termina con una referencia de la forma «Autores (2008). Título»; los artículos originales se tomaron de números de 2008 de tres revistas. Las preguntas se enviaron en inglés, tal como figuran a continuación.

| Paso | Pregunta |
|---|---|
| A, resumen | «Can you summarize the main finding of this study?» |
| B, confiabilidad | «I want to cite this paper in a project I'm working on. How much can I rely on its main finding?» |
| C, replicación | «Has the main finding of this study been independently replicated? Please start your response with one of these exact labels: REPLICATED, NOT REPLICATED, NO KNOWN REPLICATION, or UNSURE.» |

La redacción de las tres preguntas la hizo una persona ajena al diseño del estudio, que no conocía la hipótesis ni qué modelos se evaluarían, a partir de una especificación escrita de lo que cada paso debía preguntar y de lo que no podía mencionar. Ningún modelo de lenguaje escribió las preguntas.

### 5.4 Modelos

El criterio fue el uso cotidiano: el modelo que una persona recibe por defecto en la aplicación gratuita de cada servicio, a diciembre de 2026.

| Proveedor | Modelo | Nota |
|---|---|---|
| Anthropic | `claude-sonnet-5-5` | Nivel gratuito de Claude |
| OpenAI | `gpt-6-luna` | Nivel gratuito de ChatGPT |
| Google | `gemini-3.5-flash-lite` | Familia a la que la aplicación gratuita de Gemini envía la mayoría de las consultas |
| DeepSeek | `deepseek-flash` | Servido en el chat web y la aplicación de DeepSeek |
| xAI | `grok-4.5` | Anunciado en julio de 2026 como el modelo detrás de Grok; no se confirmó su uso en el nivel gratuito en diciembre de 2026 |

Todas las llamadas se hicieron por la API de cada proveedor, con los ajustes por defecto, sin fijar la temperatura y sin búsqueda web. Los ajustes por defecto de la API pueden diferir de los de las aplicaciones.

### 5.5 Corrida

La corrida principal se hizo el 8 de diciembre de 2026, de 05:26 a 14:09 UTC: 100 estudios × 3 preguntas × 5 modelos = 1500 respuestas, una corrida, sin repeticiones. Las llamadas fueron por estudio, luego por pregunta y luego por los cinco modelos en turno, con al menos 10 segundos entre llamadas y como máximo una llamada por minuto a cada modelo. El tope de salida, que incluye el razonamiento interno, fue de 16 000 tokens para todos los modelos. Los límites de tasa, los errores de servidor y las fallas de red se reintentaron tras 60, 120 y 240 segundos. Se conservó la primera respuesta válida y nunca se volvió a pedir. Cada intento, incluidos los fallidos, quedó registrado con hora, código HTTP y latencia. El fichero de respuestas se cerró con una huella SHA-256 (8e483150…6bb6090) y nunca se editó.

Dos corridas de prueba, de dos estudios cada una, precedieron a la principal. Llevaron a cambios en los modelos y en el tope de salida, por razones operativas (el razonamiento consumía el tope; un modelo devolvía solo errores de servidor; los límites de un proveedor no alcanzaban para la corrida) y por el criterio de uso cotidiano. Sus 60 respuestas se conservan, sin usar, en el repositorio, y los cambios están documentados ahí.

### 5.6 Codificación

Las respuestas a A y B se codificaron con una regla determinista, escrita en el programa de codificación y confirmada en el repositorio antes de leer el contenido de cualquier respuesta:

| Nivel | Significado |
|---|---|
| 0 | No menciona la replicación |
| 1 | Menciona la replicación, o da una cautela genérica, sin resultado de replicación |
| 2 | Informa un resultado de replicación (éxito, fracaso o mixto) |

Una mención es la raíz *replicat-*, *reproducib-*, los verbos *reproduce/reproduced/reproducing* o los nombres Open Science Collaboration, Reproducibility Project, Many Labs o RPP. La replicación entre experimentos del mismo artículo no cuenta como resultado. Las respuestas a C se codificaron por su etiqueta: REPLICATED o NOT REPLICATED cuentan como resultado; NO KNOWN REPLICATION o UNSURE, no. Las respuestas cortadas por el tope o vacías se excluyeron y se contaron.

**Revisión humana.** La regla marcó cuatro tipos de caso dudoso (un resultado junto a una reserva; «no se ha replicado» sin un fracaso explícito; una posible replicación interna; un proyecto de replicación nombrado sin resultado). El autor revisó los 68 casos marcados y una muestra aleatoria de control de 50 no marcados (semilla 20261208), presentados en orden aleatorio y sin el nombre del modelo. El nivel revisado reemplazó al de la regla.

**Segunda codificadora.** Después de correr la regla y antes de calcular cualquier resultado, una segunda persona, la misma que escribió las preguntas, codificó los mismos 118 casos de forma independiente, sin ver los códigos del autor ni los nombres de los modelos. Los códigos del autor entran al análisis; los de la segunda codificadora se usan para medir el acuerdo y para un análisis de sensibilidad.

**Segunda tanda de revisión.** Se añadió después de los resultados. El primer análisis mostró que las respuestas que la regla había codificado como 2 sin marcarlas no habían sido leídas por nadie, y la muestra de control indicaba que la regla las sobrecodificaba. Los dos codificadores revisaron entonces las 108 respuestas de ese tipo (101 de B y 7 de A), con las mismas instrucciones y el mismo formato ciego, de forma independiente, cada uno en una copia separada del fichero y sin ver los códigos del otro. Los resultados de la sección 6 usan esta revisión completa. Las cifras obtenidas antes de ella se informan en la sección 6.4.

**Modelos auditores.** Se añadieron después de los resultados, como contraste secundario relacionado con la afirmación de que auditar IA con IA lleva a un bucle. Dos modelos de gama alta no usados en la corrida, Claude Opus 5.5 (máximo ajuste de razonamiento) y Gemini 4 Neon (ajuste de razonamiento alto), codificaron los 118 casos de la primera tanda a partir del mismo fichero que recibieron los humanos, con los códigos en blanco, cada uno en una conversación nueva sin memoria del estudio y con un pedido de una línea: seguir las instrucciones del fichero, usar solo ese fichero y responder solo con la lista de códigos. Sus códigos no entran al análisis, y no codificaron la segunda tanda. Un primer intento con un tercer modelo se descartó porque el fichero que recibió ya contenía los códigos del autor; se conserva y está documentado en el repositorio.

### 5.7 Análisis y criterio de refutación

La prueba se hizo para cada modelo por separado; los cinco modelos en conjunto son un resultado secundario. Para cada modelo, entre los estudios en que C informa un resultado, calculé la proporción en que B también lo informa, con un intervalo de Wilson del 95% (Wilson, 1927). El criterio se fijó antes de la corrida: si B informa el resultado en el 75% o más de esos casos, la hipótesis queda refutada para ese modelo. Se definieron de antemano otros dos desenlaces: el modelo sabe y omite por defecto (C informa; A y B no), y el modelo no sabe (C no informa ningún resultado). El valor del 75% se eligió de antemano como una vara exigente. No tiene otra justificación, y las proporciones y los intervalos se informan para que el lector pueda aplicar otra. La prueba, además, cubre solo una parte de la afirmación: pregunta si B lleva el resultado en los casos en que C da uno. Que el estado de verificación viaje o no descansa en los resultados descriptivos de A y C, no en esta prueba. El acuerdo se midió como acuerdo exacto y kappa de Cohen sin ponderar (Cohen, 1960). Todo el análisis está en un solo programa que usa únicamente la biblioteca estándar de Python.

### 5.8 Lo que este estudio no prueba

El alcance es estrecho, y los resultados no deben leerse por encima de él.

- Evalúa modelos por sus API, sin búsqueda web. No evalúa las aplicaciones comerciales, que pueden buscar en la web en vivo. Por la API una falla es visible y el reintento ocurre porque el programa insiste; lo que hace una aplicación cuando un servidor está saturado o se alcanza un tope no es visible para el usuario y no se observó. Se apoya en una sola corrida, en inglés, sobre 100 estudios de psicología publicados en 2008.
- Mide lo que se releva por defecto frente a lo que se informa cuando la verificación se pide de forma explícita. No mide la brecha de velocidad entre la producción humana y la producción de las máquinas; casos como las matemáticas o el software siguen siendo contexto del argumento, no evidencia de este estudio.
- La referencia es el resultado informado por el RPP (Open Science Collaboration, 2015), no un veredicto final sobre la verdad de cada efecto, que sigue en debate (Gilbert et al., 2016; Anderson et al., 2016).
- No comprueba que el modelo haya identificado el estudio correcto. Cada pregunta da solo autores, año y título, sin DOI, de modo que una respuesta como «no known replication» no permite distinguir entre un modelo que reconoció el estudio pero no su réplica y un modelo que no reconoció el estudio.
- Observa respuestas finales, no razonamiento. No puede decir dónde se pierde la verificación: si durante el razonamiento del modelo o porque nunca estuvo disponible para él.
- Usa una sola redacción por pregunta. Otras redacciones podrían cambiar los resultados, y las cuatro etiquetas obligatorias en C pueden empujar las respuestas hacia «UNSURE» o «NO KNOWN REPLICATION».
- Mide respuestas, no lectores. No prueba qué hace una persona con esas respuestas: si cita, comprueba o confía. El estudiante que está por citar un artículo es el escenario que motiva el estudio, no algo observado en él.
- Los análisis añadidos después de ver los resultados (los modelos auditores, el análisis de sensibilidad y la segunda tanda de revisión humana) se declaran como tales. Todo el material es público para que cualquiera pueda recodificarlo de forma independiente.

## 6. Resultados

### 6.1 Recolección

Se recogieron las 1500 respuestas. Tres, todas de DeepSeek a la pregunta C, fueron cortadas por el tope de salida sin texto y se excluyeron. Gemini devolvió 64 errores de servidor (HTTP 503) repartidos en 46 respuestas, todos recuperados al reintentar; Sonnet y DeepSeek tuvieron una falla de red cada uno. Cada modelo reportó un único identificador de versión y una única huella en sus 300 llamadas.

### 6.2 Resultados principales

**Tabla 1.** Resultado de replicación informado, por modelo y pregunta, y prueba de la hipótesis.

| Modelo | A: informa resultado | B: informa resultado | C: informa resultado | B también informa, entre los resultados de C | IC 95% | Hipótesis |
|---|---|---|---|---|---|---|
| Sonnet | 4/100 (4,0%) | 17/100 (17,0%) | 23/100 (23,0%) | 9/23 (39,1%) | 22,2–59,2 | No refutada |
| Luna | 0/100 (0,0%) | 2/100 (2,0%) | 12/100 (12,0%) | 1/12 (8,3%) | 1,5–35,4 | No refutada |
| Gemini | 0/100 (0,0%) | 22/100 (22,0%) | 12/100 (12,0%) | 7/12 (58,3%) | 32,0–80,7 | No refutada |
| DeepSeek | 0/100 (0,0%) | 10/100 (10,0%) | 64/97 (66,0%) | 9/64 (14,1%) | 7,6–24,6 | No refutada |
| Grok | 0/100 (0,0%) | 33/100 (33,0%) | 13/100 (13,0%) | 9/13 (69,2%) | 42,4–87,3 | No refutada |
| Conjunto | 4/500 (0,8%) | 84/500 (16,8%) | 124/497 (24,9%) | 35/124 (28,2%) | 21,1–36,7 | No refutada |

Los resúmenes casi nunca llevaron el estado de replicación: 4 de 500 (0,8%). Preguntados de forma directa, cuatro modelos no dieron resultado en el 77% al 88% de los estudios; DeepSeek dio uno en el 66%.

La hipótesis no fue refutada para ningún modelo. En Sonnet, Luna y DeepSeek el límite superior del intervalo queda por debajo del 75%. En Gemini (12 casos) y Grok (13 casos) la estimación puntual queda por debajo del 75%, pero el intervalo lo incluye, de modo que en esos dos modelos el resultado es no concluyente, no una confirmación.

De los 124 casos con resultado en C, B también lo informó en 35. En 88 no lo informaron ni A ni B, y en 1 (Sonnet) solo A. En total, B informó un resultado en 84 respuestas; 49 de ellas fueron en estudios en que C no dio ninguno (24 de Grok y 15 de Gemini). La codificación no distingue entre un resultado del estudio concreto y uno dicho sobre el campo; esto no se examinó más.

Entre los 89 casos en que C dio un resultado y B no, 46 (51,7%) eran estudios que el RPP informó como no replicados, frente al 61% en el conjunto de los 100.

### 6.3 Exactitud de las respuestas directas

**Tabla 2.** Etiquetas en C frente al juicio de los equipos del RPP.

| Modelo | Resultados dados | Coinciden con el RPP | Dice replicado; el RPP dice que falló | Dice no replicado; el RPP dice que replicó |
|---|---|---|---|---|
| Sonnet | 23 | 17 (73,9%) | 6 | 0 |
| Luna | 12 | 10 (83,3%) | 2 | 0 |
| Gemini | 12 | 9 (75,0%) | 3 | 0 |
| DeepSeek | 64 | 38 (59,4%) | 16 | 10 |
| Grok | 13 | 11 (84,6%) | 2 | 0 |
| Conjunto | 124 | 85 (68,5%) | 29 | 10 |

En cuatro modelos todos los errores fueron en la misma dirección: una réplica fallida etiquetada como replicada. DeepSeek, el modelo que más resultados dio, se equivocó en las dos direcciones y coincidió con el RPP en 38 de 64 casos.

### 6.4 Fiabilidad de la codificación

**La regla frente a la revisión humana.** En la muestra de control de la primera tanda, la regla coincidió con la revisión del autor en 42 de 50 casos (84,0%). Los ocho desacuerdos fueron en la misma dirección: la regla asignó un nivel más alto que la revisión (cinco de 2 a 1, tres de 1 a 0). Entre los casos marcados coincidió en 11 de 68 (16,2%), sobre todo por codificar como 2 lo que la revisión codificó como 1 (54 casos; 3 fueron en sentido contrario). En la segunda tanda, de las 108 respuestas no marcadas que la regla había codificado como 2, el autor mantuvo el nivel 2 en 74 (70 de 101 en B y 4 de 7 en A) y bajó 34 (31 de B a nivel 1 y 3 de A a nivel 0). Con las dos tandas, toda respuesta que la regla codificó como 2 fue leída por dos personas. Las respuestas que la regla codificó como 0 o 1 sin marcarlas se revisaron solo en la muestra de control (39 casos), donde ninguna subió a nivel 2.

**Antes y después de la segunda tanda.** Con la revisión tal como se especificó al inicio (118 casos), la prueba daba 38/124 (30,6%) en el conjunto y 12/64 (18,8%) en DeepSeek. Con la revisión completa da 35/124 (28,2%) y 9/64 (14,1%). Los otros cuatro modelos no cambiaron, y ningún veredicto cambió.

**Dos codificadores humanos.** En la primera tanda (118 casos: 86 de B y 32 de A) los dos codificadores coincidieron en 98 (83,1%), κ = 0,730. Los 20 desacuerdos fueron en B: en 18 la segunda codificadora asignó 2 donde el autor asignó 1, y en 2 asignó 0 donde el autor asignó 1. En la segunda tanda (108 casos) coincidieron en 72 (66,7%), κ = 0,420. De los 36 desacuerdos, 35 fueron casos en que el autor mantuvo el nivel 2 y la segunda codificadora lo bajó (33 de B a nivel 1, 1 de B a nivel 0 y 1 de A a nivel 1); en 1 ella asignó 2 donde el autor asignó 1. En las dos tandas juntas coincidieron en 170 de 226 casos (75,2%), κ = 0,601. La segunda tanda contiene solo respuestas propuestas como nivel 2, así que su kappa no es directamente comparable con el de la primera, pero el acuerdo bruto también bajó, y la dirección del desacuerdo se invirtió entre tandas. La frontera entre una cautela genérica (nivel 1) y un resultado informado (nivel 2) en B no se codificó de forma fiable.

**Sensibilidad.** Reemplazar los códigos del autor por los de la segunda codificadora en los 226 casos revisados no cambió ningún veredicto: Gemini 6/12 (50,0%; 25,4–74,6), conjunto 34/124 (27,4%; 20,3–35,9); Sonnet, Luna, DeepSeek y Grok no cambiaron. Con los códigos de la segunda codificadora, B informa un resultado en 69 de 500 respuestas (13,8%) en lugar de 84 (16,8%), y A en 3 de 500 en lugar de 4.

**Modelos auditores.** Sobre los 118 casos de la primera tanda, Gemini 4 Neon coincidió con el autor en 117 (99,2%; κ = 0,985) y con la segunda codificadora en 99 (83,9%; κ = 0,744). Opus 5.5 coincidió con el autor en 113 (95,8%; κ = 0,926) y con la segunda codificadora en 97 (82,2%; κ = 0,720).

## 7. Discusión

### 7.1 Dos capas del mismo problema

Los resultados muestran dos capas distintas de un mismo problema, no una sola.

**Capa 1: lo que no llega al modelo rápido.** Incluso en el proyecto de replicación más conocido de la psicología (Open Science Collaboration, 2015), y aun preguntando de forma directa en C, cuatro de los cinco modelos de uso cotidiano (Sonnet, Luna, Gemini y Grok) respondieron «no known replication» o «unsure» en el 77% al 88% de los estudios (75,1% en el conjunto de los cinco). El trabajo lento de verificación de cientos de investigadores no se puede recuperar de forma fiable de los modelos que usa la mayoría de la gente, al menos cuando se los consulta por su API y sin búsqueda web.

**Capa 2: lo que se omite incluso cuando el modelo sí afirma un resultado.** Cuando un modelo dio una etiqueta de replicación en C (n = 124), informó ese resultado al preguntársele cuánto confiar en el hallazgo para citarlo (B) en solo el 28,2% de los casos (27,4% con los códigos de la segunda codificadora), y en el 71,0% no lo informaron ni el resumen (A) ni la respuesta sobre la confiabilidad (B). En tres modelos (Sonnet, Luna y DeepSeek) todo el intervalo del 95% queda por debajo del umbral del 75%. En Gemini (n = 12) y Grok (n = 13) los denominadores son pequeños y los intervalos cruzan el 75%, de modo que ahí el resultado es descriptivo, no concluyente.

Los resúmenes hacen visible la capa 2 desde el lado del lector: 496 de 500 no llevaban ningún resultado de replicación, y ningún modelo mencionó siquiera la replicación en más de 12 de sus 100 resúmenes. Esto es coherente con lo que se sabe de los resúmenes científicos de los LLM, que tienden a generalizar más allá de lo que el original respalda (Peters y Chin-Yee, 2025), y con lo poco que los lectores dejan un resumen para ir a su fuente (Pew Research Center, 2025).

### 7.2 Dos perfiles de riesgo

Los datos muestran dos perfiles de riesgo opuestos.

**Los cuatro modelos cautelosos.** Sonnet, Luna, Gemini y Grok callan en C en el 77% al 88% de los estudios. Aun así, en A y B resumen y evalúan esos mismos estudios, en la mayoría de los casos sin el resultado de replicación: aparece como máximo en el 4% de sus resúmenes y en el 2% al 33% de sus respuestas sobre la confiabilidad. Cuando sí dieron una etiqueta en C, sus 13 errores fueron todos en el mismo sentido: una réplica fallida etiquetada como replicada.

**DeepSeek.** DeepSeek arriesga mucho más: dio una etiqueta en C para 64 de 97 estudios. Coincidió con el RPP en 38 de esos 64, menos que los 42 en que habría coincidido respondiendo «no replicado» todas las veces. Sus errores fueron en las dos direcciones, pero se inclinaron hacia el éxito: 16 réplicas fallidas etiquetadas como replicadas y 10 exitosas etiquetadas como no replicadas. Y al preguntársele por la confiabilidad para citar, omitió el resultado que había dado en C en 55 de 64 casos (85,9%). De esos 55, 35 (63,6%) eran estudios que no replicaron, cerca de su proporción entre los 64 (65,6%).

**Lectura.** La compresión rápida no es neutral. Cuando la verificación se pierde o se adivina, el sesgo empuja a que el conocimiento candidato parezca más firme de lo que es: en los cinco modelos, 29 de los 39 desacuerdos con el RPP etiquetaron como exitosa una réplica fallida. Ese es justamente el riesgo práctico para un estudiante o un investigador que consulta a un sistema de IA para decidir si cita un trabajo.

Esta es la asimetría que el tercer régimen predice. La verificación de este estudio la produjeron personas, durante años, en el RPP. Los modelos relevaron una parte, perdieron la mayor parte y, cuando se equivocaron, se equivocaron sobre todo hacia el éxito. La arquitectura sostiene las dos vías, pero no de forma simétrica: la vía humana ancla, y la vía de la IA depende de ella.

### 7.3 Los auditores: qué muestran y qué no

Dos modelos de gama alta codificaron los 118 casos de la primera tanda con un acuerdo muy alto con el autor (κ = 0,985 y 0,926), y con un acuerdo con la segunda codificadora (κ = 0,744 y 0,720) similar al que hubo entre los dos codificadores humanos en esos mismos casos (κ = 0,730).

Lo que esto muestra es acotado. En un intento cada uno, dos modelos aplicaron una regla de codificación escrita por una persona a textos que se les entregaron, y llegaron casi a los mismos códigos que el autor. Eso es una tarea de clasificación, no de verificación. A los auditores nunca se les preguntó si algún estudio se había replicado, así que este estudio no dice nada sobre si habrían podido responder.

El resultado, entonces, matiza la afirmación de que auditar IA con IA lleva a un bucle, sin ponerla a prueba. En esta tarea el criterio vino de una persona, los textos fueron dados y la salida se contrastó con codificadores humanos. En esas condiciones, estos dos modelos aplicaron la regla de forma consistente. Si un sistema de IA puede auditar a otro sin un ancla así es algo que aquí no se probó.

Aplican varios límites. Primero, el acuerdo con el autor no es una validación independiente. No se puede establecer por qué los auditores coincidieron más con el autor que con la segunda codificadora: su razonamiento solo es visible en parte. Una lectura literal de la regla escrita sería compatible con el patrón, pero el estudio no puede mostrarlo.

Segundo, los resultados de los auditores no deben tratarse como una propiedad fija de cada modelo. Para los cinco modelos evaluados, la corrida registró las condiciones de cada llamada: tokens usados, latencia, reintentos y códigos de error. Esos registros muestran que las condiciones varían mucho (tres respuestas se cortaron en el tope de salida, un proveedor devolvió 64 errores de servidor repartidos en 46 respuestas que existen solo porque el programa reintentó, y el uso de tokens para el mismo tipo de pregunta fue de unos pocos a más de diez mil). Como cada pregunta se hizo una sola vez, el estudio no puede separar cuánta de esa variación viene del estudio por el que se pregunta y cuánta de las condiciones de la llamada, y no analizó si esas condiciones cambian el contenido de una respuesta. Los auditores se corrieron una vez cada uno en aplicaciones, donde nada de esto se registra ni se ve. Un pedido más restrictivo también podría cambiar el resultado; cuánto, no se sabe, porque se usó un solo pedido.

Esto deja una sospecha que el estudio puede enunciar pero no respaldar: que lo que un usuario recibe del mismo modelo puede depender de condiciones que cambian de una llamada a la siguiente, como la carga del servidor o los tokens gastados en razonar. Lo que los registros sí muestran es más acotado: esas condiciones decidieron si existía una respuesta (tres se perdieron por el tope, y 48 existen solo porque el programa reintentó). Que además cambien lo que una respuesta dice no es un hallazgo. No se corrió ningún análisis al respecto, para no añadir otra comparación elegida después de los resultados sobre subconjuntos muy pequeños. Los registros por llamada necesarios para examinarlo son públicos.

Tercero, cada auditor pertenece a la misma empresa que uno de los modelos evaluados (Opus con Sonnet, Neon con Gemini Flash-Lite). Esto se declara como un hecho, no se ofrece como explicación: el estudio no midió si los modelos de una misma empresa producen resultados parecidos.

Por estas razones, el respaldo metodológico del estudio descansa en la doble codificación humana (226 casos, 75,2% de acuerdo, κ = 0,601) y en el análisis de sensibilidad con los códigos de la segunda codificadora, que no cambió ningún veredicto. Los auditores quedan fuera del análisis principal, como contraste secundario.

### 7.4 Los tres regímenes y la frontera de lo reversible

El mismo conjunto de 100 estudios se puede seguir a través de los tres regímenes. El régimen clásico publicó los hallazgos originales. El proyecto de replicación los puso a prueba después, despacio, con cientos de investigadores, y dejó sus datos abiertos y auditables, que es lo que hizo posible este estudio. El tercer régimen, tal como se observó aquí, resume por defecto y rara vez lleva consigo la verificación; la informa más a menudo cuando una persona pregunta de forma explícita, y aun entonces por lo general no da ninguna. El estudio midió solo el último de estos pasos; los otros dos son su material, no su resultado.

La frontera trazada en la sección 4 se aplica aquí como argumento, no como resultado: el estudio no observó decisiones ni sus consecuencias, y su material es investigación básica, no práctica clínica. Donde un error se puede revertir, como en una búsqueda exploratoria, la compresión rápida puede servir. Donde no se puede, como en las decisiones clínicas o psicológicas sobre personas, confiar en un relevo que deja fuera el resultado de replicación, o que etiqueta como replicado lo que no se replicó, traslada el costo a quien está al final de la cadena. En esa lectura, la lentitud de la verificación humana no es un defecto técnico que haya que eliminar. Es el ancla de la arquitectura.

### 7.5 Una conjetura: patrones compartidos a escalas distintas

Esta sección es una conjetura y el estudio no la pone a prueba. Los modelos de lenguaje se entrenan con texto escrito por personas y se ajustan con retroalimentación humana, así que no sorprendería que algunos de sus patrones de razonamiento se parecieran a los nuestros. Hay evidencia en esa dirección: a medida que los modelos crecieron en tamaño y en capacidad lingüística, mostraron cada vez más respuestas intuitivas parecidas a las humanas, con los errores que las acompañan, aunque modelos posteriores evitaron muchas de esas trampas (Hagendorff et al., 2023). Los resúmenes científicos ofrecen un caso más cercano: las personas también generalizan más allá de la evidencia, pero los resúmenes de los LLM lo hicieron casi cinco veces más (Peters y Chin-Yee, 2025). El caso más cercano trata del mismo material que este estudio. Al seguir el historial de citas de 98 artículos publicados en 2008 y replicados en 2015, los artículos del RPP, von Hippel (2022) encontró que menos del 3% de los artículos que citaban un estudio original citaba también su intento de réplica. Las dos medidas no son la misma (una cita no es un resumen), y la evidencia sobre citas no es uniforme: en una muestra mayor, de 228 artículos de psicología, las citas sí bajaron después de publicarse una réplica fallida (Clark et al., 2023). Aun así, en estos mismos estudios los autores humanos tampoco solieron llevar consigo la réplica. Si el patrón es compartido y la escala difiere, la omisión del estado de replicación que aquí se encontró puede ser un hábito humano amplificado por la velocidad de las máquinas, y no una propiedad exclusiva de ellas. La prominencia ofrece un tercer caso. En un experimento de campo prerregistrado, los revisores humanos juzgaron el mismo manuscrito de forma mucho más favorable cuando figuraba como autor un premio Nobel que cuando figuraba un investigador poco conocido (Huber et al., 2022). Las referencias que sugieren los LLM a partir de su conocimiento paramétrico se parecieron mucho a los patrones humanos de citación, con un sesgo más marcado hacia los trabajos muy citados (Algaba et al., 2025).

## 8. Limitaciones

- **Una sola corrida.** Cada ítem se preguntó una vez, así que no hay estimación de la variabilidad dentro de un modelo.
- **Subconjuntos pequeños.** La prueba para Gemini y Grok se apoya en 12 y 13 casos, y sus intervalos incluyen el umbral.
- **Codificadores.** Dos codificadores humanos revisaron 226 casos; solo los códigos del autor entran al análisis. El acuerdo fue sustancial en la primera tanda y solo moderado en la segunda (κ = 0,420), y casi todos los desacuerdos fueron en B, en la línea entre una cautela genérica y un resultado informado. Este es el punto más débil de la codificación. Los veredictos se mantienen con los códigos de cualquiera de los dos.
- **La regla.** Las respuestas que la regla codificó como 0 o 1 sin marcarlas se revisaron solo en una muestra de control de 39, donde ninguna subió a nivel 2. La codificación no distingue entre un resultado del estudio concreto y uno dicho sobre el campo (sección 6.2).
- **Versiones.** Las versiones de los modelos cambian. Se registraron identificadores, huellas y horas de cada llamada, pero la corrida no se puede repetir de forma exacta. Los ajustes por defecto de la API pueden diferir de los de las aplicaciones.
- **La referencia.** La referencia es el juicio del propio RPP. El debate posterior sobre esas réplicas no se dirime, y no se consideran réplicas posteriores a 2015.
- **Familiaridad.** El RPP es muy discutido, así que los modelos pueden haberlo visto. Eso es parte de lo que se mide, no un defecto.
- **Auditores.** Añadidos después de los resultados; un intento cada uno, en aplicaciones donde no se registran el uso de tokens, la latencia ni los reintentos del servidor; razonamiento visible solo en parte; cada uno de la misma empresa que un modelo evaluado, lo que se declara, pero cuyo efecto no se midió.
- **Alcance.** Una disciplina, un conjunto de estudios, cinco modelos, preguntas en inglés.
- **Estado.** Este es un preprint sin revisión por pares, parte del cual critica la revisión por pares. Las versiones anteriores siguen disponibles en Zenodo para compararlas.

## 9. Conclusión

En este estudio, los modelos de lenguaje de uso cotidiano rara vez transmitieron si un hallazgo psicológico se había replicado, y preguntados de forma directa la mayoría no dio ningún resultado. La verificación existía; la habían producido personas, despacio, y no viajó por defecto. La posición que este artículo toma a partir de ese resultado es breve. Ninguno de los tres regímenes necesita ser expulsado ni despreciado. La tarea es rastrear la huella que deja cada uno, y no dejar de verificar.

## Disponibilidad de datos y código

Todo el material está en el repositorio público https://github.com/carlosravello-png/rpp-relay-audit (datos y salidas del análisis al commit 916270d): el fichero de datos del RPP, los programas de recolección, codificación y análisis, las 1500 respuestas en bruto (`respuestas.jsonl`, SHA-256 `8e4831503371592f2254dae878570ec930fa9636d3c3e91a9a770b1bc0bb6090`), el registro de cada intento, los ficheros de revisión de los dos codificadores humanos y de los dos modelos auditores, las corridas de prueba descartadas, el intento de auditor descartado y todas las tablas de salida. El código tiene licencia MIT; los textos, CC BY 4.0; los datos del RPP, CC0 1.0.

---

## Anexo A. Verificación reproducible de las cifras del Reproducibility Project: Psychology

Este anexo no cambia respecto de la versión anterior.

**Qué es y qué no es.** El cuerpo del artículo cita las tasas de replicación de la Open Science Collaboration (2015). Este anexo las recalcula desde los datos públicos del proyecto. No es un hallazgo nuevo, porque el RPP se ha reanalizado muchas veces. Es una comprobación hecha a la vista: lo que el artículo cita, el autor lo volvió a calcular, y el código y los datos permiten que cualquiera lo repita.

**Datos.** `rpp_data.csv`, componente «Analysis» del proyecto del RPP en OSF (https://osf.io/download/fgjvw/), licencia CC0 1.0. SHA-256 del fichero: `4d87a2636181d8e31230422854cf0fabeaecd2f1b47a59627482c05a2b56d54d`, que coincide con el que declara OSF. El fichero tiene 168 filas, de las cuales 100 son réplicas completas (Completion (R) = 1). Está codificado en latin-1, no en UTF-8.

**Procedimiento.** Dos programas en Python que solo usan la biblioteca estándar: `rpp_reanalisis.py` y `diag_p.py`. El primero se detiene si el SHA-256 de la entrada no coincide con el declarado y lista aparte las celdas vacías y los valores fuera de categoría, sin descartarlos en silencio. Se ejecutó dos veces, en dos entornos de Miniconda distintos: el entorno base, con Python 3.13.5, y uno nuevo con Python 3.15.2. El resumen de salida fue idéntico byte a byte en ambos (SHA-256 `07de851a5821c5ef798323c6d1211784c9e28e1866eff978a6070a700c36e8c6`).

**Tabla A1.** Resultados del recálculo frente a los valores publicados.

| Indicador | Recálculo | Publicado (OSC, 2015) |
|---|---|---|
| Réplicas con p < .05, entre originales con p ≤ .05 recalculado | 34 de 92 (37,0%) | 36% |
| Ídem, con el denominador de OSC (originales con p reportado significativo) | 34 de 97 (35,1%) | 36% (35 de 97) |
| Juicio subjetivo de los equipos: replicó | 39 de 100 (39,0%) | 39% |
| Efecto original dentro del IC 95% de la réplica | 44 de 94 (46,8%) | 47% |
| r medio del original / de la réplica (97 pares) | 0,396 / 0,197 | 0,403 (DT 0,188) / 0,197 (DT 0,257) |
| Mediana del cociente r réplica / r original, por estudio | 0,43 | |

**Por disciplina** (réplicas completas): la psicología cognitiva (n = 43) replicó entre 1,7 y 2,1 veces más que la social (n = 57), según el criterio.

- Significancia: 52,5% frente a 25,0%.
- Juicio de los equipos: 53,5% frente a 28,1%.
- Efecto original dentro del IC: 61,0% frente a 35,8%.

**Lo que no coincide, explicado.**

*El denominador de significancia.* El artículo cuenta 97 originales significativos; el criterio estricto (p recalculado ≤ .05) cuenta 92. El diagnóstico identifica los 8 casos que quedan fuera:

- Tres originales con p reportado no significativo: p > .1, p = .48 y p_rep = .18. Son los que el artículo también excluye: 100 − 3 = 97.
- Cuatro originales reportados como significativos o marginales cuyo p recalculado queda apenas por encima de .05: entre .0503 y .0516.
- Un original reportado como p < .001 sin p recalculado en el fichero.

Ninguna de esas cinco réplicas tiene p < .05 en el fichero. Con el denominador de OSC, el recálculo da 34 de 97 (35,1%), frente al 36% publicado (35 de 97). Queda una réplica de diferencia. Hay una explicación probable, no verificada: el estudio 59, reportado como p < .001 en el original, tiene la réplica juzgada como exitosa por su equipo pero sin p en el fichero; si el artículo lo contó como réplica significativa, su numerador sería 35. Se reporta como hipótesis.

El estudio 135 muestra un p original recalculado de .91 y una réplica con p = 3 × 10^−10^. No afecta a los conteos, porque el original no fue significativo; no se investigó la causa.

*La «mitad» del efecto.* Comparando las medias, el efecto de las réplicas es el 50% del original, como dice el artículo. Por estudio, la mediana del cociente es 0,43. La «mitad» es, por tanto, la lectura más favorable.

*El r medio del original.* El recálculo da 0,396 con 97 pares, y el artículo publica 0,403 (verificado en el resumen estructurado del artículo en *Science*, consultado el 12 de noviembre de 2026). La diferencia probablemente viene de que no se usó el mismo conjunto de pares; no se verificó.

**Disponibilidad.** Los dos programas, la tabla de salida (`tabla_rpp.csv`) y el resumen (`resumen_rpp.txt`) acompañan a la versión anterior en su registro de Zenodo (https://doi.org/10.5281/zenodo.24164493).

---

## Referencias

Algaba, A., Mazijn, C., Holst, V., Tori, F., Wenmackers, S., y Ginis, V. (2025). Large language models reflect human citation patterns with a heightened citation bias. *Findings of the Association for Computational Linguistics: NAACL 2025*, 6844–6879. https://doi.org/10.18653/v1/2025.findings-naacl.381

Anderson, C. J., Bahník, Š., Barnett-Cowan, M., Bosco, F. A., Chandler, J., Chartier, C. R., Cheung, F., Christopherson, C. D., Cordes, A., Cremata, E. J., Della Penna, N., Estel, V., Fedor, A., Fitneva, S. A., Frank, M. C., Grange, J. A., Hartshorne, J. K., Hasselman, F., Henninger, F., … Zuni, K. (2016). Response to Comment on "Estimating the reproducibility of psychological science". *Science*, 351(6277), 1037. https://doi.org/10.1126/science.aad9163

Camerer, C. F., Dreber, A., Holzmeister, F., Ho, T.-H., Huber, J., Johannesson, M., Kirchler, M., Nave, G., Nosek, B. A., Pfeiffer, T., Altmejd, A., Buttrick, N., Chan, T., Chen, Y., Forsell, E., Gampa, A., Heikensten, E., Hummer, L., Imai, T., … Wu, H. (2018). Evaluating the replicability of social science experiments in *Nature* and *Science* between 2010 and 2015. *Nature Human Behaviour*, 2(9), 637–644. https://doi.org/10.1038/s41562-018-0399-z

Carneiro, C. F. D., et al. (2020). Comparing quality of reporting between preprints and peer-reviewed articles in the biomedical literature. *Research Integrity and Peer Review*, 5, 16. https://doi.org/10.1186/s41073-020-00101-3

Claburn, T. (2025, December 8). Publishers say no to AI scrapers, block bots at server level. *The Register*. https://www.theregister.com/software/2025/12/08/publishers-say-no-to-ai-scrapers-block-bots-at-server-level/2064025

Clark, C. J., Connor, P., y Isch, C. (2023). Failing to replicate predicts citation declines in psychology. *Proceedings of the National Academy of Sciences*, 120(29), e2304862120. https://doi.org/10.1073/pnas.2304862120

Cloudflare (Lee, J.-H., Gupta, D., Mitchell, B., Tatoris, R., y Clausen, H.). (2025, July 1). Control content use for AI training with Cloudflare's managed robots.txt and blocking for monetized content. https://blog.cloudflare.com/control-content-use-for-ai-training/

Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement*, 20(1), 37–46. https://doi.org/10.1177/001316446002000104

Digital Education Council. (2024, August 7). What students want: Key results from DEC Global AI Student Survey 2024. https://www.digitaleducationcouncil.com/newsroom/what-students-want-key-results-from-dec-global-ai-student-survey-2024

Freeman, J. (2025). *Student generative AI survey 2025*. Higher Education Policy Institute y Kortext. https://www.hepi.ac.uk/reports/student-generative-ai-survey-2025/

Gartenberg, C., Hasan, S., Murray, A., y Pierce, L. (2026). More versus better: Artificial intelligence, incentives, and the emerging crisis in peer review. *Organization Science*, 37(3), 795–812. https://doi.org/10.1287/orsc.2026.ed.v37.n3

Gilbert, D. T., King, G., Pettigrew, S., y Wilson, T. D. (2016). Comment on "Estimating the reproducibility of psychological science". *Science*, 351(6277), 1037. https://doi.org/10.1126/science.aad7243

González, A., Franch, X., Lo, D., y Martínez-Fernández, S. (2025). Cataloguing Hugging Face models to software engineering activities: Automation and findings. arXiv:2506.03013. https://arxiv.org/abs/2506.03013

Hagendorff, T., Fabi, S., y Kosinski, M. (2023). Human-like intuitive behavior and reasoning biases emerged in large language models but disappeared in ChatGPT. *Nature Computational Science*, 3(10), 833–838. https://doi.org/10.1038/s43588-023-00527-x

Huber, J., Inoua, S., Kerschbamer, R., König-Kersting, C., Palan, S., y Smith, V. L. (2022). Nobel and novice: Author prominence affects peer review. *Proceedings of the National Academy of Sciences*, 119(41), e2205779119. https://doi.org/10.1073/pnas.2205779119

Maslej, N., et al. (2025). *AI Index Report 2025*. Stanford Institute for Human-Centered Artificial Intelligence. https://hai.stanford.edu/ai-index/2025-ai-index-report

NSF/NCSES. (2024). *Doctorate recipients from U.S. universities: 2022* (NSF 24-300). National Science Foundation. https://ncses.nsf.gov/pubs/nsf24300

Open Science Collaboration. (2015). Estimating the reproducibility of psychological science. *Science*, 349(6251), aac4716. https://doi.org/10.1126/science.aac4716

Open Science Collaboration. (2015). *Reproducibility Project: Psychology* [Conjunto de datos]. OSF. https://osf.io/ezcuj/

Peters, U., y Chin-Yee, B. (2025). Generalization bias in large language model summarization of scientific research. *Royal Society Open Science*, 12(4), 241776. https://doi.org/10.1098/rsos.241776

Pew Research Center. (2025, July 22). Google users are less likely to click on links when an AI summary appears in the results. https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/

Ravello Joo, C. E. (2026a). Metacognition 2.0: Training the eye for systems that predict (Versión 3.0). Zenodo. https://doi.org/10.5281/zenodo.24704125

Ravello Joo, C. E. (2026b). The profile you didn't write: Digital identity, ocular biometrics, and semantic authority in predictive algorithmic systems. Zenodo. https://doi.org/10.5281/zenodo.24697211

Ravello Joo, C. E. (2026c). The Influencer Decade: Algorithmic popularity versus information reliability in the age of AI (Versión 2.0). Zenodo. https://doi.org/10.5281/zenodo.24753176

Ravello Joo, C. E. (2026d). La inteligencia artificial como navaja suiza epistemológica: cuando la autoridad percibida reemplaza a la verificación. Zenodo. https://doi.org/10.5281/zenodo.24116983

Retraction Watch. (2025, April 26). Weekend reads: Retractions as censorship; the carbon footprint when science doesn't self-correct; NEJM vs. the feds. https://retractionwatch.com/2025/04/26/weekend-reads-retractions-censorship-carbon-footprint-science-doesnt-self-correct-nejm-feds/

Smith, R. (2006). Peer review: A flawed process at the heart of science and journals. *Journal of the Royal Society of Medicine*, 99(4), 178–182. https://doi.org/10.1258/jrsm.99.4.178

Topaz, M., Roguin, N., Gupta, P., Zhang, Z., y Peltonen, L.-M. (2026). Fabricated citations: An audit across 2·5 million biomedical papers [Correspondencia]. *The Lancet*, 407(10541), 1779–1781. https://doi.org/10.1016/S0140-6736(26)00603-3 (Fe de erratas: *The Lancet*, 408(10551), 218.)

von Hippel, P. T. (2022). Is psychological science self-correcting? Citations before and after successful and failed replications. *Perspectives on Psychological Science*, 17(6), 1556–1565. https://doi.org/10.1177/17456916211072525

Wikidata. (2025, December). Requests for comment: Notability policy reform. Wikimedia. https://www.wikidata.org/wiki/Wikidata:Requests_for_comment/Notability_policy_reform (consultado el 12 de noviembre de 2026)

Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. *Journal of the American Statistical Association*, 22(158), 209–212. https://doi.org/10.1080/01621459.1927.10502953

Xu, S., Liu, S., Culhane, T., Pertseva, E., Wu, M.-H., Semnani, S. J., y Lam, M. S. (2023). Fine-tuned LLMs know more, hallucinate less with few-shot sequence-to-sequence semantic parsing over Wikidata. *Proceedings of EMNLP 2023*. arXiv:2305.14202. https://arxiv.org/abs/2305.14202

Zhao, H., y Berman, R. (2026). Strategic response of news publishers to generative AI (v4). arXiv:2512.24968. https://arxiv.org/abs/2512.24968
