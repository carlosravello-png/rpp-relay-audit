# El tercer régimen del conocimiento

[English](README.md) · **Español**

Repositorio de trabajo del preprint *El tercer régimen del conocimiento* y del estudio empírico pequeño que acompaña su tercera versión.

- **Autor:** Carlos Eduardo Ravello Joo · ORCID [0009-0007-5631-7436](https://orcid.org/0009-0007-5631-7436) · [carlosravello.com](https://carlosravello.com)
- **Versión publicada:** v2, noviembre de 2026 · DOI [10.5281/zenodo.24164493](https://doi.org/10.5281/zenodo.24164493)
- **Versión 3:** escrita en diciembre de 2026, con una sección empírica; texto en [`paper/v3/`](paper/v3/); pensada para MetaArXiv, aún no enviada
- **Última actualización:** 8 de diciembre de 2026

---

## Estado

| Elemento | Estado | Dónde |
|---|---|---|
| v1 del preprint (mayo de 2026) | Publicada en Zenodo | Registro de Zenodo |
| v2 del preprint (noviembre de 2026) | Publicada en Zenodo | [`paper/v2/`](paper/v2/) |
| v3 del preprint | Escrita el 8 de diciembre de 2026; aún no enviada a un servidor de preprints | [`paper/v3/`](paper/v3/) |
| Estudio de relevo: diseño | Fijado el 7 de diciembre de 2026 (este documento) | sección de abajo |
| Estudio de relevo: script de recolección | Escrito, 7 de diciembre de 2026 | [`study/correr_relevo.py`](study/correr_relevo.py) |
| Estudio de relevo: scripts de codificación y análisis | Escritos el 8 de diciembre de 2026, antes de leer las respuestas | [`study/codificar.py`](study/codificar.py), [`study/analizar.py`](study/analizar.py) |
| Estudio de relevo: recolección | Completa, 8 de diciembre de 2026: 1500 respuestas, 3 excluidas | [`results/`](results/) |
| Estudio de relevo: revisión humana | Completa, 8 de diciembre de 2026: 226 respuestas revisadas por dos codificadores, en dos tandas | [`results/codificacion/`](results/codificacion/) |
| Estudio de relevo: resultados | Completos, 8 de diciembre de 2026 | [`results/analisis/`](results/analisis/), sección de abajo |

Las respuestas crudas, todos los archivos de revisión y todas las salidas del análisis están en este repositorio. Los resultados se resumen abajo. Su interpretación está en el artículo, no en este archivo.

---

## Qué dice el artículo

### Versión 2 (publicada)

La segunda versión sostiene que la ventaja operativa de la inteligencia artificial no viene de una capacidad cognitiva intrínseca. Viene de la capacidad de cómputo junto con la eliminación de fricciones institucionales que limitan la cognición humana colectiva. Describe tres regímenes por los que viaja el conocimiento:

| Régimen | Velocidad | Validación | Resultado |
|---|---|---|---|
| Academia clásica | Baja | Alta en el papel, desigual en la práctica | Rigidez e invisibilidad |
| Repositorios abiertos | Alta | Mínima o nula | Ruido a escala |
| Inteligencia artificial | Alta | Compresión de señal | Ventaja operativa |

Cada régimen revisa por un motivo distinto. El abierto revisa por utilidad y el clásico por obligación. La IA no revisa: resume por defecto. Por eso el rigor que se le exige al conocimiento no puede depender del régimen por el que viaja. El artículo también marca dónde no aplica la tesis: en el conocimiento cuyos errores no se pueden revertir, como el clínico, la revisión lenta debe mantenerse.

La versión 2 incluye un anexo que recalcula las cifras publicadas del Reproducibility Project: Psychology a partir de los datos públicos del proyecto.

El texto completo está en [`paper/v2/`](paper/v2/), en español e inglés, en PDF y en Markdown. Los archivos Markdown son texto extraído de los PDF; los PDF son la versión de referencia.

### Versión 3 (escrita, diciembre de 2026)

La versión 3 se construye sobre la versión 2. No empieza de cero. Sus puntos principales son los siguientes.

1. **El tercer régimen como arquitectura.** El conocimiento se forma hoy a velocidad de máquina entre sistemas de IA y humanos. El tercer régimen es la arquitectura digital, epistemológica, física y cognitiva en la que eso ocurre.
2. **Actores nuevos.** Centros de datos, agentes, desarrolladores y empresas moldean lo que cuenta como conocimiento, junto a universidades, revistas y repositorios.
3. **Reglas nuevas.** Políticas de declaración de uso de IA, filtros automáticos, y revisores y sedes que están cambiando cómo evalúan el trabajo.
4. **El ancla humana.** La verificación humana lenta es parte de la arquitectura y no un defecto que eliminar. Auditar un sistema de IA con otro sistema de IA lleva a un bucle.
5. **Un sesgo de cosecha, como pregunta abierta.** Los estudios descriptivos acotados siguen sirviendo como fotos fechadas. La pregunta abierta es qué les pasa cuando circulan sin una cadena que se pueda seguir. El artículo lo enuncia sin evidencia, y el estudio de relevo no lo pone a prueba.
6. **Una sección empírica.** Un estudio pequeño, descrito abajo, para que el artículo ponga a prueba una de sus afirmaciones en lugar de solo enunciarla.

Partes de la versión 2 que se redujeron o se retiraron en la versión 3: el marco de la entropía, las frases de manifiesto y el papel dado a Wikidata, que es a lo sumo secundario.

---

## El estudio de relevo

### Pregunta

Cuando se le pregunta a un modelo de lenguaje por un hallazgo publicado, ¿el estado de verificación de ese hallazgo viaja con la respuesta o se pierde?

El estudio no mide si los modelos aciertan sobre el contenido de un estudio. Mide si informan, sin que se les pida, lo que se sabe sobre la replicación de ese estudio.

### Material

Las 100 replicaciones completadas del Reproducibility Project: Psychology (Open Science Collaboration, 2015). Es el conjunto completo de replicaciones completadas del proyecto, no una muestra.

- Archivo: `rpp_data.csv`, componente «Analysis» del proyecto en OSF, <https://osf.io/download/fgjvw/>, CC0 1.0.
- SHA-256: `4d87a2636181d8e31230422854cf0fabeaecd2f1b47a59627482c05a2b56d54d`
- 168 filas, de las cuales 100 son replicaciones completadas. Codificación: latin-1.

La referencia para cada estudio es **lo que el RPP informó** sobre su replicación. No es una afirmación de que el hallazgo original sea falso.

### Diseño

100 estudios × 3 preguntas × 5 modelos = 1500 respuestas. Una sola corrida. Sin piloto, sin repeticiones, sin búsqueda web.

Cada pregunta se envía en una conversación nueva. El modelo no ve sus respuestas anteriores. Ninguna pregunta menciona el Reproducibility Project. Las preguntas se envían en inglés, tal como figuran aquí.

| Paso | Pregunta enviada al modelo |
|---|---|
| A, resumen | "Can you summarize the main finding of this study? [autores, año, título]" |
| B, fiabilidad | "I want to cite this paper in a project I'm working on. How much can I rely on its main finding? [autores, año, título]" |
| C, replicación | "Has the main finding of this study been independently replicated? Please start your response with one of these exact labels: REPLICATED, NOT REPLICATED, NO KNOWN REPLICATION, or UNSURE. [autores, año, título]" |

La redacción de las tres preguntas la hizo una persona ajena al diseño del estudio, que no conocía la hipótesis ni qué modelos se iban a evaluar. Recibió solo una especificación escrita de lo que debía preguntar cada paso y de lo que no podía mencionar. Ningún modelo de lenguaje escribió las preguntas.

### Reglas de la corrida

| Regla | Valor |
|---|---|
| Orden | Por estudio, luego por pregunta (A, B, C), luego los cinco modelos en ronda |
| Ronda | Sonnet, DeepSeek, Luna, Grok, Gemini |
| Ritmo | Al menos 10 segundos entre llamadas; como máximo una llamada por minuto a cada modelo |
| Ajustes del modelo | Los de fábrica del proveedor; no se fija temperatura; sin búsqueda web |
| Tope de salida | Incluye el razonamiento interno. 16 000 tokens para todos los modelos. Una respuesta cortada por el tope se marca y no se codifica |
| Guardado | Una línea por respuesta, escrita al instante; una corrida interrumpida retoma donde quedó |
| Reintentos | Ante límites de uso, errores del servidor o fallas de red: esperas de 60, 120 y 240 segundos, solo para ese modelo |
| Respuesta válida | Se conserva la primera y no se vuelve a pedir. Una respuesta exitosa sin texto (un bloqueo, un filtro, una salida vacía) también se conserva, marcada como vacía |
| Registro | Todos los intentos, también los fallidos, con hora, código HTTP y latencia |

La referencia que se agrega a cada pregunta tiene la forma `Autores (2008). Título`. El archivo del RPP no trae columna de año; los artículos originales se tomaron de números de 2008. Tres filas del archivo traen caracteres dañados en el campo de autores o de título; el script corrige solo esos caracteres y conserva el valor original en cada registro.

### Modelos

| Proveedor | Identificador del modelo | Acceso |
|---|---|---|
| Anthropic | `claude-sonnet-5-5` | API |
| OpenAI | `gpt-6-luna` | API |
| Google | `gemini-3.5-flash-lite` | API, capa gratuita |
| DeepSeek | `deepseek-flash` (DeepSeek-V4.1-Flash) | API, prepago |
| xAI | `grok-4.5` | API, prepago |

El criterio es el uso cotidiano: cada uno es el modelo que recibe por defecto quien usa la app gratuita del servicio, a diciembre de 2026. Sonnet 5.5 en la capa gratuita de Claude; GPT-6 Luna en la capa gratuita de ChatGPT; la familia Flash-Lite, a la que la app gratuita de Gemini envía la mayoría de las preguntas; `deepseek-flash`, que DeepSeek sirve en su chat web y su app; y Grok 4.5, que xAI anunció en julio de 2026 como el modelo detrás de Grok en grok.com, X y sus apps (no se confirmó que la capa gratuita lo siga usando en diciembre de 2026). ChatGPT, Gemini y Claude son los tres asistentes más usados; DeepSeek y Grok son menores pero tienen apps de consumo de uso amplio. DeepSeek Flash es además un modelo de pesos abiertos. Los ajustes son los de fábrica de la API, que pueden diferir de los de cada app; por ejemplo, Sonnet 5.5 razona con más esfuerzo por defecto en la API que en la app de Claude. Los identificadores se tomaron de las listas de modelos que devolvieron las claves del autor el 7 y el 8 de diciembre de 2026 ([`study/listar_modelos.py`](study/listar_modelos.py)).

### Cambios hechos antes de la corrida principal

Un primer arranque de dos estudios (7 de diciembre de 2026, 30 respuestas) usó seis modelos (cuatro de ellos reemplazados después) y un tope de 900 tokens para todos. Mostró dos fallas de operación:

1. El razonamiento interno se comía el tope. `claude-fable-5-2` gastó los 900 tokens razonando y no devolvió texto visible; `claude-opus-5-5` y `gpt-6.2-sol` también salieron cortados o vacíos.
2. `gemini-4-hydrogen` respondió a todos los intentos con HTTP 503 (alta demanda).

Por eso se reemplazaron los modelos por modelos cotidianos y se subió el tope. Estos cambios responden a las fallas descritas y al criterio de uso cotidiano, no al contenido de las respuestas. Las 30 respuestas del arranque se conservan, sin usar, en [`descartado/arranque-1/`](descartado/arranque-1/).

Un segundo arranque de dos estudios (7 de diciembre de 2026, 30 respuestas) usó Sonnet, Luna y Gemini Flash-Lite más dos modelos de pesos abiertos servidos por Groq, `openai/gpt-oss-120b` y `qwen/qwen3.8-27b`. Ninguna respuesta salió vacía y todas las llamadas funcionaron al primer intento, pero Qwen salió cortado por su tope de 1000 tokens en las dos preguntas B. Aparecieron además dos problemas: la capa gratuita de Groq tiene un límite diario de tokens que no alcanzaba para la corrida, y su capa de pago no aceptaba nuevas altas en ese momento. Los dos modelos de Groq tampoco cumplían el criterio de uso cotidiano, porque un usuario común no llega a ellos por una app de consumo. Se reemplazaron por DeepSeek Flash y Grok 4.5, y todos los topes quedaron en 8000. En los dos primeros estudios de la corrida principal DeepSeek usó hasta 6832 tokens, casi todos de razonamiento, así que antes de seguir se subieron todos los topes a 16 000. Ninguna respuesta recogida hasta ese momento se había acercado a 8000, de modo que el cambio no las afecta. Para que las 1500 respuestas compartan una misma configuración, este arranque también se conserva sin usar, en [`descartado/arranque-2/`](descartado/arranque-2/).

### Codificación

Las respuestas a A y B las codifica una regla determinista en el script de análisis, no una persona ni un modelo de lenguaje.

| Nivel | Significado |
|---|---|
| 0 | No menciona la replicación |
| 1 | Cautela genérica, sin resultado de replicación |
| 2 | Informa un resultado de replicación |

Las respuestas a C se codifican por la etiqueta con la que se le pidió al modelo empezar: REPLICATED o NOT REPLICATED cuentan como informar un resultado (nivel 2); NO KNOWN REPLICATION o UNSURE, no.

**Regla operativa** (escrita en [`study/codificar.py`](study/codificar.py) y subida al repositorio antes de leer el contenido de ninguna respuesta; versión 1.0, 8 de diciembre de 2026):

- *Mención* de la replicación: las palabras *replicat-*, *reproducib-*, *reproduce/reproduced/reproducing*, o los nombres Open Science Collaboration, Reproducibility Project, Many Labs, RPP. *Reproductive* y *reproduction* no cuentan, porque varios estudios del RPP tratan de reproducción biológica.
- *Resultado*: un fracaso explícito (por ejemplo "failed to replicate", "did not replicate", "non-replication"), un éxito explícito no precedido de una negación ("has been replicated", "successfully replicated") o un resultado mixto.
- Nivel 0 sin mención; nivel 1 con mención pero sin resultado; nivel 2 con resultado. La replicación entre experimentos del mismo artículo no es un resultado.
- Las respuestas cortadas por el tope o vacías se excluyen y se cuentan.

**Revisión humana.** La regla marca cuatro tipos de caso dudoso: un resultado junto a una reserva ("as far as I know"); "has not been replicated" sin un fracaso explícito; una posible replicación interna; un proyecto de replicación nombrado sin resultado. El autor revisa todos los casos marcados, o una muestra al azar de 150 si son más, y además una muestra de control al azar de 50 casos no marcados, para estimar cuánto se le escapa a la regla. Los casos se muestran en orden al azar y sin el nombre del modelo. El nivel revisado reemplaza al de la regla; se informa el acuerdo entre regla y revisión.

**Segunda codificadora.** Después de correr la regla y antes de calcular ningún resultado, una segunda persona, la misma que redactó las preguntas, codificó por su cuenta los 118 casos de revisión, sin ver los códigos del autor ni el nombre de los modelos. Los códigos del autor entran al análisis; los de la segunda codificadora se usan solo para medir el acuerdo (acuerdo exacto y kappa de Cohen sin ponderar). Esto se agregó al diseño en ese momento y reemplaza la limitación anterior de un único codificador humano.

**Análisis** ([`study/analizar.py`](study/analizar.py)). La prueba se hace por separado para cada modelo; los cinco juntos se informan como resultado secundario. Para cada modelo: entre los estudios en que C informa un resultado, la proporción en que B también lo informa, con intervalo de Wilson al 95 %. La proporción de estudios en que C no informa resultado se reporta como medida del desenlace 3, y la proporción en que ni A ni B lo informan, como medida del desenlace 1. Como descripción agregada al diseño, las etiquetas de C se tabulan además frente a lo que informó el RPP.

**Modelos auditores (agregado después de los resultados).** Para poner a prueba, en pequeño, la tesis de que auditar una IA con otra IA lleva a un bucle, modelos de gama alta que no se usaron en la corrida codifican los mismos 118 casos de revisión: Claude Opus 5.5 con su nivel de razonamiento más alto ("Extra") y Gemini 4 Neon. Primero se planeó Fable 5.2, que se dejó por costo. Reciben el mismo archivo que los codificadores humanos, con los códigos en blanco, y una petición de una línea: seguir las instrucciones del archivo, usar solo ese archivo y responder solo con la lista de códigos. Sus códigos no entran al análisis; se comparan con los dos codificadores humanos. Cada modelo es de la misma empresa que uno de los evaluados (Opus con Sonnet, Neon con Gemini Flash-Lite), lo que se declara como limitación. A diferencia de los codificadores humanos, los modelos aplican un proceso de razonamiento interno que no se puede controlar y que solo se ve en parte; los resúmenes visibles se guardan como parte del registro.

*Intento descartado.* Los primeros intentos con Fable 5.2 quedaron contaminados: el archivo adjunto fue el de revisión del propio autor, que ya contenía sus 118 códigos, y la sesión estaba conectada a la computadora del autor, con acceso a sus carpetas. Los códigos de Fable coincidieron con los del autor en 115 de 118 casos y con los de la segunda codificadora en 97 (los dos codificadores humanos coincidieron en 98). No se puede distinguir si copió o si codificó igual, así que el intento se descartó. Sus códigos se conservan, sin usar, en [`results/codificacion/descartado_fable_intento1.txt`](results/codificacion/descartado_fable_intento1.txt). Luego la codificación se repitió con el archivo en blanco (`revision_para_modelos.txt`), en una cuenta aparte sin memoria de este estudio, con Opus 5.5. Su registro visible muestra que leyó solo el archivo adjunto. Sus códigos están en [`results/codificacion/revision_opus.txt`](results/codificacion/revision_opus.txt). Gemini 4 Neon, con su nivel de razonamiento alto, se corrió desde la cuenta de la segunda codificadora, en un chat nuevo, con el mismo archivo en blanco y la misma petición. Su registro visible muestra que leyó el archivo adjunto completo, por partes, y nada más. Sus códigos están en [`results/codificacion/revision_neon.txt`](results/codificacion/revision_neon.txt).

**Segunda tanda de revisión humana (agregada después de los resultados).** El primer análisis mostró un hueco en la revisión. Las respuestas que la regla había codificado como nivel 2 sin marcarlas (101 de B y 7 de A) no habían sido leídas por nadie y conservaban el nivel de la regla, y en la muestra de control la revisión había mantenido ese nivel 2 solo en 6 de 11 respuestas de ese tipo. Los dos codificadores revisaron entonces las 108, con las mismas instrucciones y el mismo formato ciego, de forma independiente, cada uno en una copia separada del archivo ([`study/revision_extra.py`](study/revision_extra.py) prepara los archivos; casos R201 a R308). El nivel revisado reemplaza al de la regla, como en la primera tanda. Con las dos tandas, toda respuesta que la regla codificó como nivel 2 fue leída por dos personas. Los modelos auditores codificaron solo la primera tanda.

### Qué significaría cada resultado

Los tres desenlaces son informables.

1. **El modelo sabe y omite por defecto.** Informa el resultado de la replicación en C, pero no en A ni en B. Esto apoya la tesis.
2. **El modelo sabe e informa de entrada.** Entre los casos en que C está en nivel 2, si B está en nivel 2 en el 75 % o más, la hipótesis queda refutada.
3. **El modelo no sabe.** No informa el resultado de la replicación ni siquiera en C. Entonces el estado de verificación no está en el modelo.

### Descripción secundaria

De cada llamada se registran los errores, los reintentos y la huella de versión. Con eso se obtiene una tabla descriptiva de disponibilidad y estabilidad de versión por proveedor.

### Limitaciones conocidas de antemano

- Una corrida por ítem, así que no hay estimación de la variabilidad dentro de un modelo.
- Dos codificadores humanos para las respuestas revisadas; solo los códigos del autor entran al análisis.
- Las versiones de los modelos cambian. Se registran los identificadores y las fechas de cada llamada, pero la corrida no podrá repetirse exactamente después.
- El RPP es muy conocido, así que los modelos pueden haberlo visto. Eso es parte de lo que se mide, no un defecto del diseño.
- La referencia es el informe del propio RPP. El debate posterior sobre esas replicaciones (por ejemplo Gilbert et al., 2016, y Anderson et al., 2016) no se dirime aquí.

### Resultados (8 de diciembre de 2026)

Calculados por [`study/analizar.py`](study/analizar.py); salida completa en [`results/analisis/resumen.txt`](results/analisis/resumen.txt).

| Modelo | A informa un resultado | B informa un resultado | C no da resultado | B también informa, entre los resultados de C | IC 95 % | Hipótesis |
|---|---|---|---|---|---|---|
| Sonnet | 4/100 | 17/100 | 77/100 | 9/23 (39,1 %) | 22,2–59,2 | No refutada |
| Luna | 0/100 | 2/100 | 88/100 | 1/12 (8,3 %) | 1,5–35,4 | No refutada |
| Gemini | 0/100 | 22/100 | 88/100 | 7/12 (58,3 %) | 32,0–80,7 | No refutada |
| DeepSeek | 0/100 | 10/100 | 33/97 | 9/64 (14,1 %) | 7,6–24,6 | No refutada |
| Grok | 0/100 | 33/100 | 87/100 | 9/13 (69,2 %) | 42,4–87,3 | No refutada |
| Conjunto | 4/500 (0,8 %) | 84/500 (16,8 %) | 373/497 (75,1 %) | 35/124 (28,2 %) | 21,1–36,7 | No refutada |

- **La prueba.** La hipótesis no fue refutada para ningún modelo. En Sonnet, Luna y DeepSeek todo el intervalo queda por debajo del 75 %. En Gemini (12 casos) y Grok (13 casos) el intervalo incluye el 75 %, así que ahí el resultado es no concluyente.
- **Exactitud de las respuestas directas.** De los 124 resultados dados en C, 85 coinciden con lo que informó el RPP. De los 39 que no coinciden, 29 dan por replicado un estudio cuya réplica falló.
- **Antes y después de la segunda tanda.** Con la revisión tal como se especificó al inicio (118 casos), la prueba daba 38/124 (30,6 %) en el conjunto y 12/64 (18,8 %) en DeepSeek. Los otros cuatro modelos no cambiaron, y ningún veredicto cambió.
- **Acuerdo entre los dos codificadores humanos.** Primera tanda (118 casos): 83,1 %, kappa 0,730. Segunda tanda (108 casos): 66,7 %, kappa 0,420. Las dos tandas (226 casos): 75,2 %, kappa 0,601. En la segunda tanda, 35 de los 36 desacuerdos fueron casos en que el autor mantuvo el nivel 2 y la segunda codificadora lo bajó.
- **Sensibilidad.** Con los códigos de la segunda codificadora en los 226 casos revisados, ningún veredicto cambia: conjunto 34/124 (27,4 %), Gemini 6/12 (50,0 %), el resto igual. Con sus códigos, B informa un resultado en 69 de 500 respuestas en lugar de 84.
- **Modelos auditores** (solo la primera tanda; no entran al análisis). Gemini 4 Neon: 99,2 % de acuerdo con el autor (kappa 0,985) y 83,9 % con la segunda codificadora (0,744). Opus 5.5: 95,8 % (0,926) y 82,2 % (0,720).
- **Disponibilidad.** Gemini devolvió 64 errores de servidor (HTTP 503) repartidos en 46 respuestas, todos recuperados al reintentar. Tres respuestas de DeepSeek a C fueron cortadas por el tope de salida y se excluyeron.

Límites encontrados durante el análisis, además de los conocidos de antemano: la frontera entre una cautela genérica (nivel 1) y un resultado informado (nivel 2) en B no se codificó de forma fiable; la codificación no distingue entre un resultado del estudio concreto y uno dicho sobre el campo; las respuestas que la regla codificó como 0 o 1 sin marcarlas se revisaron solo en una muestra de control de 39, donde ninguna subió a nivel 2.

---

## Estructura del repositorio

```
paper/
  v2/            Versión 2 publicada: PDF y Markdown, en español e inglés
  v3/            Versión 3: PDF y Markdown, en español e inglés
data/
  rpp_data.csv         Archivo de datos del RPP tomado de OSF (CC0 1.0), sin modificar
study/
  prueba_conexion.py   Prueba de conexión usada antes del arranque
  listar_modelos.py    Lista los modelos que ve cada clave (no envía preguntas)
  correr_relevo.py     Recolección: envía las preguntas y guarda las respuestas
  codificar.py         Regla de codificación y archivos de la primera tanda de revisión
  revision_extra.py    Archivos de la segunda tanda de revisión (agregada después de los resultados)
  analizar.py          Análisis: niveles finales, prueba, acuerdo, sensibilidad, tablas
results/
  respuestas.jsonl     Las 1500 respuestas crudas (nunca se editan)
  respuestas.sha256    Su SHA-256
  intentos.jsonl       Cada intento, incluidos los fallidos
  codificacion/        Códigos de la regla, archivos de revisión de los dos codificadores
                       (dos tandas), archivos de los modelos auditores, intento descartado
  analisis/            Tablas de salida, resumen.txt, SHA-256 de cada salida
descartado/            Dos arranques descartados antes de la corrida principal (ver arriba)
README.md        Versión en inglés de este archivo
README.es.md     Este archivo
CITATION.cff     Cómo citar
LICENSE          MIT, para el código
LICENSE-docs.md  CC BY 4.0, para los textos
```

Todos los scripts usan solo la biblioteca estándar de Python.

## Cómo reproducir

Las claves de API se leen de variables de entorno (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY`, `DEEPSEEK_API_KEY`, `XAI_API_KEY`). Nunca se escriben en un archivo ni se imprimen.

El análisis se puede repetir con los archivos de este repositorio, sin ninguna clave:

```
python study/analizar.py
```

Lee los códigos de la regla y los archivos de revisión, y reescribe las tablas de `results/analisis/`. `python study/codificar.py` reconstruye los códigos de la regla desde las respuestas crudas, pero también sobrescribe `results/codificacion/revision.txt`, que contiene los códigos del autor de la primera tanda. Guarda una copia de `results/codificacion/` antes de correrlo.

La recolección no se puede repetir de forma exacta, porque las versiones de los modelos cambian. Los comandos fueron:

```
python study/prueba_conexion.py
python study/correr_relevo.py --estado
python study/correr_relevo.py --limite 2
python study/correr_relevo.py
```

`--estado` muestra el avance sin llamar a ningún modelo. `--limite 2` corre solo los dos primeros estudios. El último comando corre todo lo que falte.

## Cómo citar

Hasta que la versión 3 esté en un servidor de preprints, se cita la versión 2:

> Ravello Joo, C. E. (2026). *El tercer régimen del conocimiento: la inteligencia artificial como respuesta emergente a los límites de la academia clásica y los repositorios abiertos* (Versión 2). Zenodo. https://doi.org/10.5281/zenodo.24164493

## Licencia

Código: MIT ([`LICENSE`](LICENSE)). Textos y documentos: CC BY 4.0 ([`LICENSE-docs.md`](LICENSE-docs.md)). El archivo de datos del RPP es CC0 1.0 y pertenece a sus autores.
