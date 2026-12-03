# Bitácora de prompts — EV09

**Evidencia:** GA1-220501094-01-AA1-EV09  
**Aprendiz:** Nicolás Muñoz Hernández · **Ficha:** 3223873  
**Proyecto:** Churn en plataformas digitales  
**Repositorio:** https://github.com/nicolasmunosh/proyecto-churn

> P01–P11 son prompts literales enviados en esta conversación. Las evidencias y verificaciones enlazan los artefactos revisados.

## 0. Catálogo de técnicas de prompting

| Técnica del catálogo | Prompts que la incluyen |
|---|---|
| Zero-shot | P01 y P04 |
| Few-shot | P07, con un ejemplo de hallazgo como patrón de redacción |
| Rol o persona | P01, P04 y P10 |
| Contexto estructurado | P01–P11 |
| Formato de salida | P01–P10 |
| Delimitadores | P11 |
| Restricciones | P01–P11 |
| Cadena de pensamiento (paso a paso) | P09 |
| Descomposición o encadenamiento de prompts | P05 y P10 |
| Refinamiento iterativo | P08 y P10 |
| Autoverificación o crítica | P02–P11 |
| Generación de alternativas | P06 |

## Ficha del proyecto

| Campo | Registro |
|---|---|
| Aprendiz | Nicolás Muñoz Hernández |
| Ficha | 3223873 |
| Proyecto | Churn en plataformas digitales |
| Pregunta analítica reformulada | ¿Qué patrones de interacción, frecuencia de uso y soporte se asocian con el churn en los dos datasets disponibles? |
| Tipo de análisis | Descriptivo |
| Asistente y modelo de esta revisión | Copilot SDK en VS Code · `gpt-6-luna` |
| Alcance | Los datos no ofrecen una ventana uniforme de 30 días y no se entrenó ni validó un modelo predictivo. |

## 1. Planteamiento: pregunta analítica y subpreguntas

**Técnica(s) identificadas:** Zero-shot; rol o persona; contexto estructurado; formato de salida; restricciones.
**Herramienta/modelo:** Copilot SDK en VS Code · `gpt-6-luna`.
**Objetivo:** Ajustar la pregunta a lo que realmente permiten responder los datasets y proponer subpreguntas medibles.

**Prompt literal enviado en esta conversación:**

```text
Actúa como analista de datos para mi proyecto de churn. Tengo dos datasets procesados: suscripción SaaS (2.800 filas) y Telco (4.250 filas). La pregunta original menciona los primeros 30 días, pero los datos no tienen una ventana temporal uniforme para ese periodo. Reformula el alcance como análisis descriptivo y propone de 3 a 5 subpreguntas que se puedan responder con las columnas disponibles de uso, recencia, tickets, fallos de pago y llamadas al servicio. Devuelve una tabla con subpregunta, dataset, columnas y análisis posible. No inventes variables ni afirmes predicción validada o causalidad.
```

**Evidencia:** [Informe, contexto y pregunta](reports/analytical_report.md#3-contexto-y-pregunta-analítica).
**Verificación y ajuste:** el informe incluye cuatro subpreguntas y aclara que no existe una ventana uniforme de 30 días; se mantiene el alcance descriptivo.

## 2. Diccionario de datos y verificación del dataset

**Técnica(s) identificadas:** Contexto estructurado; formato de salida; restricciones; autoverificación.
**Herramienta/modelo:** Copilot SDK en VS Code · `gpt-6-luna`.
**Objetivo:** Documentar todas las columnas procesadas, su tipo y unidad sin inventar información.

**Prompt literal enviado en esta conversación:**

```text
Revisa los nombres de columnas y tipos de los dos Parquet procesados del proyecto. Construye un diccionario separado por dataset con estas columnas: variable, descripción, tipo Pandas, tipo estadístico y unidad. Incluye cada columna exactamente una vez. No inventes unidades: escribe “no documentada” cuando no conste en los datos o la fuente. Al final cuenta las columnas de cada dataset y compáralas con el esquema real.
```

**Evidencia:** [Diccionario de datos](reports/data_dictionary.md).
**Verificación y ajuste:** se leyeron los dos Parquet con Pandas. Los nombres y tipos coinciden exactamente: 19 columnas de suscripción y 28 de Telco (47 en total); las unidades no especificadas se identifican como no documentadas.

## 3. Carga y validación de los datos

**Técnica(s) identificadas:** Contexto estructurado; formato de salida; restricciones; autoverificación.
**Herramienta/modelo:** Copilot SDK en VS Code · `gpt-6-luna`.
**Objetivo:** Comprobar la carga reproducible de los Parquet y contrastar su estructura con el diccionario.

**Prompt literal enviado en esta conversación:**

```text
Revisa la celda de carga de notebooks/analytical_report.ipynb. Usa rutas relativas desde el proyecto para leer subscription_features.parquet y telco_features.parquet. Para ambos DataFrames muestra shape, dtypes e info(); verifica las dimensiones esperadas (2.800 × 19 y 4.250 × 28) y que las columnas coincidan con el diccionario. Si algo no coincide, informa el problema en vez de ocultarlo con valores predeterminados.
```

**Evidencia:** [Notebook analítico](notebooks/analytical_report.ipynb), momento 3.
**Verificación y ajuste:** se ejecutó esta celda desde el directorio `notebooks/`: `ROOT` encontró `data/processed` mediante la ruta relativa `..`. Los `shape` fueron `(2800, 19)` y `(4250, 28)`; `dtypes` e `info()` mostraron las columnas esperadas, que coinciden en nombre y tipo con el diccionario. No se encontraron nulos ni discrepancias.

## 4. Análisis univariado

**Técnica(s) identificadas:** Zero-shot; rol o persona; contexto estructurado; formato de salida; restricciones; autoverificación.
**Herramienta/modelo:** Copilot SDK en VS Code · `gpt-6-luna`.
**Objetivo:** Resumir variables cuantitativas y categóricas con estadísticas y frecuencias calculadas sobre los datos.

**Prompt literal enviado en esta conversación:**

```text
Actúa como analista de datos. Con los DataFrames cargados, calcula describe() para las variables cuantitativas relevantes y value_counts() con frecuencias absolutas y relativas para las cualitativas. Muestra las salidas antes de interpretarlas. Resume las cifras principales en Markdown con unidades y no inventes valores. Distingue los resultados de suscripción y Telco.
```

**Evidencia:** [Notebook analítico](notebooks/analytical_report.ipynb), momento 4; [resultados univariados](reports/analytical_report.md#61-análisis-univariado).
**Verificación y ajuste:** `describe()` se calculó para cuatro variables cuantitativas de suscripción y seis de Telco; `value_counts()` muestra conteos y porcentajes para los campos categóricos seleccionados. Las salidas se guardaron antes de la interpretación. El informe resume medias, medianas, rangos y frecuencias con unidades documentadas; las unidades desconocidas se identifican como no documentadas.

## 5. Análisis bivariado y por segmentos

**Técnica(s) identificadas:** Contexto estructurado; descomposición; restricciones; autoverificación.
**Herramienta/modelo:** Copilot SDK en VS Code · `gpt-6-luna`.
**Objetivo:** Comparar conteos y tasas de churn por segmentos, y revisar relaciones cuantitativas sin unir poblaciones distintas.

**Prompt literal enviado en esta conversación:**

```text
Con los dos datasets por separado, calcula con groupby() y agg() el número de clientes, cancelaciones y tasa de churn para cada grupo real de uso, recencia, tickets, fallos de pago, llamadas de servicio y uso diurno. Calcula la tasa como media de churn 0/1 e incluye denominadores. Para pares cuantitativos pertinentes, calcula correlación y prepara el diagrama de dispersión. Revisa posibles atípicos con IQR. No unas los datasets ni interpretes asociación como causalidad.
```

**Evidencia:** [Notebook analítico](notebooks/analytical_report.ipynb), momento 5; [resultados bivariados](reports/analytical_report.md#6-resultados).
**Verificación y ajuste:** se calcularon conteos, cancelaciones y tasas con denominadores para los seis grupos de ambos datasets. Se verificaron correlaciones de Pearson para siete pares y se guardó una tabla en el notebook; se conserva el diagrama de dispersión de uso semanal frente a recencia. IQR encontró 25 posibles valores atípicos en minutos diurnos y 335 llamadas al servicio por encima del límite; no se eliminaron.

## 6. Visualización de datos

**Técnica(s) identificadas:** Contexto estructurado; formato de salida; restricciones; generación de alternativas; autoverificación.
**Herramienta/modelo:** Copilot SDK en VS Code · `gpt-6-luna`.
**Objetivo:** Asegurar que las figuras sean pertinentes, reproducibles y legibles.

**Prompt literal enviado en esta conversación:**

```text
Revisa las visualizaciones del análisis EV09. El entregable requiere al menos cinco figuras y tres tipos distintos. Compara los gráficos apropiados para cada relación (barras, histograma, dispersión o boxplot) y selecciona los que mejor la representen. Usa título, ejes etiquetados, unidades y una interpretación. Guarda los PNG en reports/figures/ con nombres en inglés. Si una tasa ya está expresada como porcentaje, no la vuelvas a multiplicar por 100. Comprueba el número de figuras y los valores representados.
```

**Evidencia:** [Figuras EV09](reports/figures/) y [Notebook analítico](notebooks/analytical_report.ipynb).
**Verificación y ajuste:** se verificaron ocho PNG y cuatro tipos: cinco gráficos de barras, un histograma, un diagrama de dispersión y un boxplot. Los títulos, ejes y unidades están presentes; las tasas se convierten una sola vez desde 0–1 y coinciden con los resultados por grupos. Las etiquetas numéricas usan coma decimal.

## 7. Hallazgos, respuesta a la pregunta y recomendaciones

**Técnica(s) identificadas:** Contexto estructurado; few-shot; formato de salida; restricciones; autoverificación.
**Herramienta/modelo:** Copilot SDK en VS Code · `gpt-6-luna`.
**Objetivo:** Redactar conclusiones y acciones respaldadas por resultados reales, sin convertir asociaciones descriptivas en predicciones.

**Prompt literal enviado en esta conversación:**

```text
Usa los resultados guardados en el notebook y el informe. Ejemplo del formato de hallazgo: “Uso bajo: 76,3 % de churn frente a 52,3 % en uso medio; implica priorizar una revisión de clientes con baja actividad”. Redacta de 3 a 5 hallazgos con dato, comparación e implicación, responde la pregunta analítica y propone al menos 3 recomendaciones accionables. Incluye limitaciones y no inventes cifras ni afirmes causalidad o predicción validada.
```

**Evidencia:** [Respuesta y hallazgos](reports/analytical_report.md#7-respuesta-a-la-pregunta-analítica-y-hallazgos-clave) y [recomendaciones](reports/analytical_report.md#8-recomendaciones).
**Verificación y ajuste:** se redactaron cinco hallazgos con comparación e implicación, cinco recomendaciones y una respuesta que delimita el alcance descriptivo. Las cifras se cotejaron con las salidas guardadas; no se afirma causalidad ni predicción validada.

## 8. Informe analítico

**Técnica(s) identificadas:** Contexto estructurado; formato de salida; restricciones; refinamiento iterativo; autoverificación.
**Herramienta/modelo:** Copilot SDK en VS Code · `gpt-6-luna`.
**Objetivo:** Revisar el cumplimiento de los diez apartados y la trazabilidad de las cifras y referencias.

**Prompt literal enviado en esta conversación:**

```text
Revisa reports/analytical_report.md frente a la estructura EV09 de diez apartados. Comprueba portada, resumen ejecutivo, contexto, datos, metodología, resultados con figuras numeradas e interpretadas, respuesta y hallazgos, recomendaciones, limitaciones, próximos pasos y referencias APA 7. Para cada cifra, verifica que haya una salida correspondiente en el notebook. Señala referencias incompletas o afirmaciones que contradigan el alcance descriptivo; devuelve una lista de hallazgos y correcciones concretas
```

**Evidencia:** [Informe Markdown](reports/analytical_report.md) y [versión PDF](reports/analytical_report.pdf).
**Verificación y ajuste:** se confirmaron los diez apartados, ocho figuras con resultados en el notebook, cinco hallazgos con comparación e implicación, cinco recomendaciones y límites descriptivos. Se añadió trazabilidad a los notebooks de preparación y calidad, citas en el texto y orden alfabético de referencias. La fuente Telco sigue pendiente de una referencia al dataset original; el informe identifica explícitamente esta limitación.

## 9. Versionamiento y documentación del repositorio

**Técnica(s) identificadas:** Contexto estructurado; formato de salida; restricciones; paso a paso; autoverificación.
**Herramienta/modelo:** Copilot SDK en VS Code · `gpt-6-luna`.
**Objetivo:** Contrastar estructura, historial, ramas, commits, etiquetas y documentación de ejecución.

**Prompt literal enviado en esta conversación:**

```text
Revisa README.md, git status, las ramas, los commits y las etiquetas del repositorio EV09. Comprueba la secuencia feature/analytical-report → develop → main y los mensajes de commit mínimos de la guía. Confirma que el README incluya pregunta, resultados con 1–2 figuras, estructura, instrucciones reproducibles y enlace a prompts.md. Devuelve un resumen de lo que está publicado y lo que sigue local. No propongas reescribir ni mover etiquetas ya publicadas.
```

**Evidencia:** [README](README.md) y el historial de Git del repositorio.
**Verificación y ajuste:** el commit `c67ac1c` de `feature/analytical-report` está incluido en las ramas publicadas `develop` y `main`, pero la rama feature no tiene una referencia remota. `v1.0.0` y `v1.0.1` están publicadas. El árbol de trabajo actual tiene cambios sin commit sobre `main`. El README contiene pregunta, resultados con dos figuras, estructura, instrucciones reproducibles y enlace a `prompts.md`, aunque su pregunta todavía plantea predicción en primeros 30 días y contradice el alcance descriptivo. Los asuntos de commits EV09 siguen mayormente el formato tipo: resumen; `8a0b542` tiene una comilla sobrante al final. No encontré una copia de la guía de commits dentro del repositorio para verificar otros requisitos específicos. No se modificaron commits ni etiquetas.

## 10. Sustentación

**Técnica(s) identificadas:** Rol o persona; contexto estructurado; formato de salida; restricciones; descomposición; refinamiento iterativo.
**Herramienta/modelo:** Copilot SDK en VS Code · `gpt-6-luna`.
**Objetivo:** Preparar una presentación de 8–10 minutos y comprobar que las diapositivas reflejen el análisis.

**Prompt literal enviado en esta conversación:**

```text
Actúa como asesor de sustentación de un proyecto de ciencia de datos. Prepara una exposición EV09 de 8 a 10 minutos en 5–8 diapositivas, o como recorrido del informe. Incluye problema y pregunta, datos y preparación, 2–3 visualizaciones, respuesta y recomendaciones, limitaciones y un ejemplo de prompt inicial, refinamiento y verificación. Usa solo cifras del informe y deja claro que no se validó un modelo predictivo. Entrega un guion breve por diapositiva y preguntas probables del instructor.
```

**Evidencia:** [Presentación](reports/EV09_sustentacion.pptx) y [guion de sustentación](docs/sustentacion_EV09.md).
**Verificación y ajuste:** se generaron ocho diapositivas con tres visualizaciones y una pregunta alineada con el alcance descriptivo. El guion asigna 8 minutos y 50 segundos, e incluye extractos literales de P01, P05 y P08, más preguntas probables y respuestas. La presentación y el guion no afirman que exista un modelo predictivo validado.

## 11. Depuración y corrección de errores

**Técnica(s) identificadas:** Delimitadores; contexto estructurado; restricciones; autoverificación.
**Herramienta/modelo:** Copilot SDK en VS Code · `gpt-6-luna`.
**Objetivo:** Corregir el doble escalado de porcentajes y evitar cambios no relacionados.

**Prompt literal enviado en esta conversación:**

```text
Diagnostica este problema en el generador del informe: la tabla entrega la tasa en porcentaje (por ejemplo, 76,3), pero la función de barras vuelve a multiplicarla por 100. Revisa específicamente <<scripts/generate_ev09_outputs.py: save_bar() y el cálculo de las columnas de tasa porcentual>>. Explica la causa y aplica el cambio mínimo. Verifica que el grupo de bajo uso muestre 76,3 % y no 7.629,1 %. No cambies archivos ajenos a la generación de las figuras.
```

**Evidencia:** [Generador EV09](scripts/generate_ev09_outputs.py) y [figura de churn por uso](reports/figures/subscription_usage_churn_bars.png).
**Verificación y ajuste:** el generador utiliza directamente la tasa porcentual y la figura muestra 76,3 % para uso bajo.

## 12. Resumen y reflexión sobre el uso de la IA

### Matriz de técnicas incluidas por apartado

| Apartado | Técnicas aplicadas |
|---|---|
| 1. Planteamiento | Zero-shot; rol; contexto; formato; restricciones |
| 2. Diccionario | Contexto; formato; restricciones; autoverificación |
| 3. Carga y validación | Contexto; formato; restricciones; autoverificación |
| 4. Análisis univariado | Zero-shot; rol; contexto; formato; restricciones; autoverificación |
| 5. Análisis bivariado | Contexto; descomposición; restricciones; autoverificación |
| 6. Visualización | Contexto; formato; restricciones; alternativas; autoverificación |
| 7. Hallazgos | Contexto; few-shot; formato; restricciones; autoverificación |
| 8. Informe | Contexto; formato; restricciones; refinamiento iterativo; autoverificación |
| 9. Versionamiento | Contexto; formato; restricciones; paso a paso; autoverificación |
| 10. Sustentación | Rol; contexto; formato; restricciones; descomposición; refinamiento |
| 11. Depuración | Delimitadores; contexto; restricciones; autoverificación |

### Errores detectados

| Error | Verificación o corrección |
|---|---|
| Primera ejecución con un kernel sin Matplotlib. | Se utilizó el kernel del entorno `proyecto-churn`. |
| Comandos de publicación y creación de etiqueta pegados juntos. | Se separaron y se verificó la etiqueta publicada. |
| Tasa porcentual multiplicada por 100 una segunda vez. | Se corrigió el generador y se revisaron las figuras. |

### Reflexión final

1. **¿En qué apartados ayudó más la IA y por qué?** La IA me ayudó principalmente a organizar y completar el informe analítico. También me sirvió para revisar la presentación de los resultados y preparar los materiales del proyecto.
2. **¿Qué técnica dio mejores resultados?** Me resultó útil trabajar de forma iterativa: primero avanzar con los resultados y luego revisar y corregir el cumplimiento de EV09.
3. **¿Qué decisiones tomé durante el trabajo?** Aclaré que la actividad anterior correspondía a EV05. Mantuve los datasets separados porque no comparten una llave ni representan la misma población. Presenté los resultados como asociaciones descriptivas.
4. **¿Qué aprendí sobre pedir ayuda a la IA?** Aprendí que dar contexto, especificar el resultado esperado y verificar las respuestas ayuda a obtener un trabajo más útil y confiable.

### Declaración de uso responsable

**Nombre:** Nicolás Muñoz Hernández  
**Fecha:** 3 de diciembre de 2026
**Declaración:** Utilicé la inteligencia artificial como apoyo para analizar y documentar el proyecto. Revisé que el notebook funciona y contrasté las cifras con sus resultados. Las decisiones y conclusiones finales son mi responsabilidad; no compartí datos personales o sensibles en los prompts.
