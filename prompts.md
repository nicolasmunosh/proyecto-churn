# Bitácora de prompts â€“ Proyecto final de ciencia de datos

**Evidencia:** GA1-220501094-01-AA1-EV09 â€“ Proyecto final: informe analítico de la idea de proyecto de ciencia de datos

> Esta bitácora contiene prompts preparados y los prompts que apoyaron la generación de los artefactos EV09. Los campos que todavía no correspondan a una conversación real deben completarse cuando se conserve la evidencia completa.

## Ficha del proyecto

| Campo                   | Registro                                                                                                                                             |
| ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| Aprendiz                | Nicolás Muñoz Hernández                                                                                                                           |
| Ficha                   | 3223873                                                                                                                                              |
| Nombre del proyecto     | Churn en plataformas digitales                                                                                                                       |
| Pregunta analítica     | ¿Qué patrones de interacción, frecuencia de uso y nivel de soporte técnico en los primeros 30 días permiten predecir el riesgo de cancelación? |
| URL del repositorio     | `https://github.com/nicolasmunosh/proyecto-churn`                                                                                                    |
| Asistentes de IA usados | Copilot SDK en VS Code; completar el modelo exacto utilizado                                                                                         |

## Catalogo de tecnicas utilizadas

Las técnicas se registran con los nombres definidos en la actividad: **Rol o persona, Contexto estructurado, Formato de salida, Restricciones, Descomposición o encadenamiento de prompts, Refinamiento iterativo, Autoverificación, Generación de alternativas, Few-shot, Delimitadores y Zero-shot**.

---

## 1. Planteamiento: pregunta analítica y subpreguntas

**Prompt 1**

| Campo                   | Registro                                                                               |
| ----------------------- | -------------------------------------------------------------------------------------- |
| Herramienta y versionn  | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar           |
| Tecnica(s) de prompting | Rol o persona, contexto estructurado, formato de salida, restricciones                 |
| Objetivo del prompt     | Revisar la pregunta principal y convertirla en subpreguntas medibles                   |
| Evidencia del resultado | `reports/analytical_report.md`, secciones 3 y 7, y `notebooks/analytical_report.ipynb` |

```text
Actúa como analista de datos senior especializado en retención de clientes.

Mi proyecto analiza cancelación de suscripciones y tiene la siguiente pregunta analítica:
«¿Qué patrones de interacción, frecuencia de uso y nivel de soporte técnico en los primeros 30 días permiten predecir el riesgo de cancelación?»

Contexto verificable:
- Hay dos datasets separados y no se deben combinar.
- subscription_features.parquet tiene 2800 filas y variables como avg_weekly_usage_hours, last_login_days_ago, support_tickets, payment_failures, plan_type y churn.
- telco_features.parquet tiene 4250 filas y variables como account_length, number_customer_service_calls, total_day_minutes, international_plan y churn.
- Los datos no contienen una ventana real uniforme de primeros 30 días; se deben usar variables acumuladas disponibles.

Propón entre 3 y 5 subpreguntas que puedan responderse únicamente con estas variables. Para cada subpregunta indica las columnas, una operación de Pandas, el tipo de gráfico y una interpretación que evite afirmar causalidad.
Responde en una tabla Markdown y no inventes variables ni cifras.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes. Deben descartarse subpreguntas que requieran datos temporales no disponibles y verificarse que las columnas sugeridas existen con `DataFrame.columns`.

**Prompt 2**

| Campo                    | Registro                                                                     |
| ------------------------ | ---------------------------------------------------------------------------- |
| Herramienta y versión | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar |
| Técnica(s) de prompting | Restricciones, refinamiento iterativo, autoverificación                     |
| Objetivo del prompt      | Refinar las subpreguntas para mantener el alcance descriptivo                |
| Evidencia del resultado  | `reports/analytical_report.md`, sección 4                                   |

```text
Revisa las subpreguntas propuestas y elimina cualquier texto que implique causalidad, predicción validada o existencia de una ventana de 30 días.

Solo conserva subpreguntas que puedan responderse con análisis descriptivo por categorías y medidas de churn:
1. Uso agregado o frecuencia.
2. Recencia de actividad.
3. Tickets o llamadas de soporte.
4. Fallos de pago o características del plan.

Devuelve una lista numerada con: subpregunta, variables, operación de Pandas y limitación. Después señala explícitamente si la pregunta principal excede lo que permiten los datos y por qué.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes. Se debe contrastar la lista final con el README y con `data/processed/`.

---

## 2. Diccionario de datos y verificación del dataset

**Prompt 1**

| Campo                    | Registro                                                          |
| ------------------------ | ----------------------------------------------------------------- |
| Herramienta y versión | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar |
| Técnica(s) de prompting | Contexto estructurado, formato de salida, restricciones           |
| Objetivo del prompt      | Preparar el formato del diccionario de datos                      |
| Evidencia del resultado  | `notebooks/analytical_report.ipynb`, celda de carga y validación |

```text
Genera una plantilla de diccionario de datos para dos DataFrames procesados.

Usa únicamente estas columnas reales del primer DataFrame:
user_id, signup_date, plan_type, avg_weekly_usage_hours, support_tickets, payment_failures,
tenure_months, last_login_days_ago, churn, usage_group, tickets_group, payment_group,
recency_group, flag_low_usage, flag_many_tickets, flag_payment_failures, flag_inactive,
risk_flags, risk_level.

Usa únicamente estas columnas reales del segundo DataFrame:
customer_id, state, account_length, area_code, international_plan, voice_mail_plan,
number_vmail_messages, total_day_minutes, total_day_calls, total_eve_minutes, total_eve_calls,
total_night_minutes, total_night_calls, total_intl_minutes, total_intl_calls,
number_customer_service_calls, churn, service_calls_group, day_usage_group, flag_intl_plan,
flag_many_calls, flag_high_day_usage, risk_flags, risk_level, total_minutes, total_calls,
total_charge, zero_day_usage.

Devuelve dos tablas Markdown con: dataset, variable, descripción, dtype de Pandas, tipo estadístico y unidad. No inventes descripciones que no puedas justificar con el nombre y contexto del proyecto.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes. Los tipos reales deben confirmarse con `dtypes` y los campos deben compararse exactamente con `shape` y `columns`.

**Prompt 2**

| Campo                    | Registro                                                                     |
| ------------------------ | ---------------------------------------------------------------------------- |
| Herramienta y versión | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar |
| Técnica(s) de prompting | Delimitadores, autoverificación, restricciones                              |
| Objetivo del prompt      | Revisar pendientes de calidad conocidos                                      |
| Evidencia del resultado  | `notebooks/analytical_report.ipynb`, secciones de análisis univariado       |

```text
Revisa el siguiente diagnóstico ya documentado y identifica qué problemas siguen pendientes:

<diagnostico>
No hay duplicados exactos ni por identificador.
No se encontraron nulos ni cadenas vacías.
Hay dos clientes de Telco con 0 minutos diurnos.
signup_date quedó como texto en el dataset original y churn aparece en dos formatos.
tenure_months no es coherente con signup_date en el dataset sintético.
Los datasets no se combinan porque no comparten clave ni población.
</diagnostico>

Para cada problema indica: estado, acción aplicada o pendiente, código de Pandas para verificarlo y justificación.
No uses una acción correcta para el CSV como si fuera correcta para Parquet sin comprobar el dtype.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes. Deben ejecutarse las validaciones sobre los archivos procesados y corregirse cualquier afirmación no reproducible.

---

## 3. Carga y validación de los datos

**Prompt 1**

| Campo                    | Registro                                                                     |
| ------------------------ | ---------------------------------------------------------------------------- |
| Herramienta y versión | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar |
| Técnica(s) de prompting | Rol o persona, restricciones, formato de salida                              |
| Objetivo del prompt      | Generar código reproducible de carga y validación                          |
| Evidencia del resultado  | `notebooks/analytical_report.ipynb`, secciones de análisis bivariado        |

```text
Actúa como especialista en notebooks reproducibles de ciencia de datos.

Escribe una celda de Python para el notebook notebooks/analytical_report.ipynb que:
- importe pandas;
- use rutas relativas a la raíz del proyecto;
- cargue data/processed/subscription_features.parquet y data/processed/telco_features.parquet;
- muestre shape, dtypes e info();
- confirme que `subscription_features` tiene 2800 filas y `telco_features` tiene 4250 filas;
- use asserts solo si esas cantidades han sido confirmadas en los archivos procesados.

Responde solo con código Python y comentarios breves. No uses rutas absolutas ni dependencias externas adicionales.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes con el kernel del entorno `.venv`. Comparar la salida con el diccionario y reiniciar el notebook antes de validar.

---

## 4. Análisis univariado

**Prompt 1**

| Campo                    | Registro                                                        |
| ------------------------ | --------------------------------------------------------------- |
| Herramienta y versión | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar |
| Técnica(s) de prompting | Descomposición, contexto estructurado, formato de salida       |
| Objetivo del prompt      | Crear análisis descriptivo reutilizable                        |
| Evidencia del resultado  | `reports/figures/` y `reports/analytical_report.md`, sección 6 |

```text
En un notebook de Pandas, genera el análisis univariado para estas variables del dataset subscription_features:
- avg_weekly_usage_hours
- last_login_days_ago
- support_tickets
- payment_failures
- plan_type
- churn

Para las cuatro variables cuantitativas usa describe(), media, mediana, desviación estándar y cuartiles.
Para las variables cualitativas usa value_counts() y value_counts(normalize=True), incluyendo porcentajes.
Después de cada salida, añade una celda Markdown con una interpretación breve que diga qué muestra el dato y por qué importa para la pregunta analítica sin atribuir causalidad.
No inventes datos ni uses una columna que no esté en el DataFrame.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes. Los resultados deben coincidir con las tablas y descripciones mostradas por el notebook.

**Prompt 2**

| Campo                    | Registro                                                                     |
| ------------------------ | ---------------------------------------------------------------------------- |
| Herramienta y versión | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar |
| Técnica(s) de prompting | Restricciones, generación de alternativas, autoverificación                |
| Objetivo del prompt      | Verificar gráficos univariados                                              |
| Evidencia del resultado  | `reports/analytical_report.md`, secciones 7 y 8                              |

```text
Propón un gráfico adecuado para cada variable de subscription_features usada en el análisis univariado:
avg_weekly_usage_hours, last_login_days_ago, support_tickets, payment_failures, plan_type y churn.

Entrega una tabla con variable, tipo estadístico, gráfico recomendado, argumento y posible interpretación.
Después verifica si el gráfico evita mostrar porcentajes como conteos o mezclar escalas distintas.
Usa Matplotlib o Seaborn y no uses variables que no existan.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes. Deben aplicar las reglas de la tabla EV08 y guardar las figuras en `reports/figures/`.

---

## 5. Análisis bivariado y por segmentos

**Prompt 1**

| Campo                    | Registro                                                         |
| ------------------------ | ---------------------------------------------------------------- |
| Herramienta y versión | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar |
| Técnica(s) de prompting | Rol o persona, contexto estructurado, paso a paso                |
| Objetivo del prompt      | Responder subpreguntas con tablas por grupo                      |
| Evidencia del resultado  | `reports/analytical_report.md` y `reports/analytical_report.pdf` |

```text
Actúa como analista de retención y escribe código de Pandas descriptivo.

Usa subscription_features para calcular, por separado:
1. tasa de churn por usage_group;
2. tasa de churn por recency_group;
3. tasa de churn por tickets_group;
4. tasa de churn por payment_group;
5. tasa de churn por plan_type.

En cada cálculo usa groupby(...).agg(n=('churn','size'), churn_rate=('churn','mean')) y ordena el resultado de forma clara.
Después usa telco_features para calcular la tasa de churn por service_calls_group y por day_usage_group.
No combines los datasets. No afirmes causalidad ni predicción. Añade una celda Markdown después de cada tabla con la interpretación basada solo en los resultados.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes. Las tasas deben recalcularse en pandas y cotejarse con las tablas obtenidas por el código.

**Prompt 2**

| Campo                    | Registro                                              |
| ------------------------ | ----------------------------------------------------- |
| Herramienta y versión | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar |
| Técnica(s) de prompting | Descomposición, formato de salida, autoverificación |
| Objetivo del prompt      | Revisar relaciones cuantitativas y atípicos          |
| Evidencia del resultado  | `README.md`, `requirements.txt` y `prompts.md`        |

```text
Revisa las variables cuantitativas y las variables binarias de churn de ambos datasets.

Para subscription_features identifica una posible relación entre avg_weekly_usage_hours y churn con:
- tasa de churn por bins definidos a partir de los resultados, no con umbrales inventados;
- diagrama de cajas o barras agrupadas según corresponda;
- comprobación de valores atípicos con IQR.

Para telco_features repite el proceso con number_customer_service_calls y total_day_minutes.

Para ambas tablas, marca los valores atípicos y explica su posible influencia sin eliminar filas salvo que exista una justificación documentada.
Devuelve código ejecutable y una lista de controles de coherencia.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes. Deben compararse los rangos calculados y explicar si el IQR identifica pocos o muchos casos.

---

## 6. Visualización de datos

**Prompt 1**

| Campo                    | Registro                                                                        |
| ------------------------ | ------------------------------------------------------------------------------- |
| Herramienta y versión | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar |
| Técnica(s) de prompting | Contexto estructurado, formato de salida, restricciones                         |
| Objetivo del prompt      | Generar cinco visualizaciones con Matplotlib                                    |
| Evidencia del resultado  | Pendiente de crear las diapositivas finales; usar este prompt como preparación |

```text
Escribe código de Python con pandas y matplotlib para crear al menos cinco figuras y al menos tres tipos de gráficos entre histogramas, barras, boxplots y gráficos de líneas si existe una variable temporal válida.

Cada figura debe:
- tener título descriptivo;
- etiquetar ambos ejes con nombre y unidad;
- incluir leyenda si aplica;
- guardarse en reports/figures/ con nombres en inglés;
- incluir una interpretación Markdown breve después del gráfico.

No uses fechas solo para simular una serie temporal si no hay una frecuencia temporal adecuada.
No compartas datos personales; usa los dos datasets procesados ya anonimizados.
Devuelve primero la lista de figuras propuestas y luego el código completo.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes. Revisar que los archivos PNG existan, que tengan buena resolución y que las cifras coincidan con el notebook.

**Prompt 2**

| Campo                    | Registro                                                                          |
| ------------------------ | --------------------------------------------------------------------------------- |
| Herramienta y versión | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar |
| Técnica(s) de prompting | Few-shot, refinamiento iterativo                                                  |
| Objetivo del prompt      | Mejorar títulos y interpretaciones de las figuras                                |
| Evidencia del resultado  | `notebooks/analytical_report.ipynb` y el registro de depuración de este apartado |

```text
Usa este patrón de interpretación:
«Se observa [resultado cuantificado]. La diferencia es [comparación]. Esto sugiere [implicación limitada], pero no demuestra causalidad porque [limitación].»

Aplica ese formato a las interpretaciones de las figuras finales y reemplaza los datos de ejemplo que te proporcione por los resultados reales del notebook.
No inventes cifras y no uses palabras como prueba, causa o predicción si el análisis es descriptivo.
Devuelve una lista numerada de interpretaciones de entre 40 y 70 palabras.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes. Cada cifra debe localizarse en una salida del notebook y cada interpretación debe describir solo lo que muestra la gráfica.

---

## 7. Hallazgos, respuesta a la pregunta y recomendaciones

**Prompt 1**

| Campo                    | Registro                                                                                                        |
| ------------------------ | --------------------------------------------------------------------------------------------------------------- |
| Herramienta y versión | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar |
| Técnica(s) de prompting | Contexto estructurado, formato de salida, restricciones                                                         |
| Objetivo del prompt      | Redactar hallazgos basados en cifras reales                                                                     |
| Evidencia del resultado  | Artefactos existentes en `notebooks/`, `reports/` y `README.md`; adjuntar el commit exacto después de versionar |

```text
Actúa como analista de datos que prepara un informe ejecutivo.

A continuación entregaré los resultados reales en formato Markdown o tablas. Usa solo esos datos:

<pegar resultados reales de las tablas bivariadas>
<pegar porcentajes o diferencias calculadas>
<pegar relación entre variables cuantitativas>

Redacta:
- una respuesta a la pregunta analítica;
- 3 a 5 hallazgos;
- 3 recomendaciones accionables;
- una sección de limitaciones.

Para cada hallazgo usa exactamente: qué se encontró, qué evidencia lo demuestra y qué implica.
No inventes cifras, no infieras causalidad y no sugieras que existe una ventana real de primeros 30 días si los datos no la contienen.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes. Se deben comprobar todas las cifras contra las celdas del notebook y toda recomendación contra un hallazgo encontrado.

**Prompt 2**

| Campo                    | Registro                                                                                                        |
| ------------------------ | --------------------------------------------------------------------------------------------------------------- |
| Herramienta y versión | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar |
| Técnica(s) de prompting | Autoverificación, refinamiento iterativo                                                                       |
| Objetivo del prompt      | Detectar afirmaciones débiles o cifras no respaldadas                                                          |
| Evidencia del resultado  | Artefactos existentes en `notebooks/`, `reports/` y `README.md`; adjuntar el commit exacto después de versionar |

```text
Revisa el borrador siguiente y devuelve una tabla con tres columnas: afirmación, problema detectado y corrección propuesta.

<pegar borrador de hallazgos y recomendaciones>

Marca especialmente:
- cifras sin salida visible en el notebook;
- afirmaciones causales;
- asociaciones presentadas como predicción;
- recomendaciones sin evidencia directa;
- referencias a una ventana de 30 días no disponible;
- confusión entre los dos datasets.
Después entrega una versión corregida.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes. Cada corrección debe aceptarse solo si puede demostrarse con una tabla, gráfica o salida reproducible.

---

## 8. Informe analítico

**Prompt 1**

| Campo                    | Registro                                                                                                        |
| ------------------------ | --------------------------------------------------------------------------------------------------------------- |
| Herramienta y versión | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar |
| Técnica(s) de prompting | Rol o persona, contexto estructurado, formato de salida                                                         |
| Objetivo del prompt      | Crear la estructura completa del informe                                                                        |
| Evidencia del resultado  | Artefactos existentes en `notebooks/`, `reports/` y `README.md`; adjuntar el commit exacto después de versionar |

```text
Actúa como redactor técnico de informes de ciencia de datos.

Organiza el informe analytical_report.md con estos diez apartados:
1. Portada;
2. Resumen ejecutivo;
3. Contexto y pregunta analítica;
4. Datos;
5. Metodología;
6. Resultados;
7. Respuesta a la pregunta y hallazgos;
8. Recomendaciones;
9. Limitaciones y próximos pasos;
10. Referencias APA 7.

Incluye marcadores claros para insertar figuras numeradas y cifras reales.
No redactes resultados ni referencias que no hayan sido verificadas.
Mantén el resumen ejecutivo en máximo media página y usa lenguaje descriptivo.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes. Comparar los diez apartados con la plantilla y comprobar que cada cifra tenga una salida correspondiente en el notebook.

**Prompt 2**

| Campo                    | Registro                                                                                                        |
| ------------------------ | --------------------------------------------------------------------------------------------------------------- |
| Herramienta y versión | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar |
| Técnica(s) de prompting | Restricciones, refinamiento iterativo, autoverificación                                                        |
| Objetivo del prompt      | Revisar coherencia y formato APA                                                                                |
| Evidencia del resultado  | Artefactos existentes en `notebooks/`, `reports/` y `README.md`; adjuntar el commit exacto después de versionar |

```text
Revisa el informe siguiente como revisor académico:

<pegar informe o secciones seleccionadas>

Devuelve:
1. una lista de cifras y referencias que no puedes verificar;
2. inconsistencias entre el informe y el notebook;
3. afirmaciones que exceden el análisis;
4. problemas de redacción o estructura.

No inventes referencias. Solo conserva fuentes que tengan URL o datos bibliográficos verificables.
Después aplica las correcciones directamente al texto.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes. Las referencias deben verificarse manualmente y el PDF debe representar el mismo contenido que el Markdown.

---

## 9. Versionamiento y documentación del repositorio

**Prompt 1**

| Campo                    | Registro                                                                                                        |
| ------------------------ | --------------------------------------------------------------------------------------------------------------- |
| Herramienta y versión | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar |
| Técnica(s) de prompting | Contexto estructurado, formato de salida, restricciones                                                         |
| Objetivo del prompt      | Preparar README y requisitos de ejecución                                                                      |
| Evidencia del resultado  | Artefactos existentes en `notebooks/`, `reports/` y `README.md`; adjuntar el commit exacto después de versionar |

```text
Actualiza el README de un proyecto de ciencia de datos con:
- descripción y pregunta analítica;
- resumen de resultados basado solo en cifras verificadas;
- estructura del repositorio;
- instrucciones reproducibles para Windows;
- enlace a prompts.md;
- instrucciones para ejecutar el notebook analytical_report.ipynb.

No uses resultados futuros ni afirmes que la actividad fue publicada si aún no ocurrió.
Usa rutas con barras normales solo dentro de Markdown.
No agregues dependencias que no estén realmente importadas por el notebook.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes. Ejecutar el procedimiento en un entorno limpio y comparar `requirements.txt` con las importaciones reales.

**Prompt 2**

| Campo                    | Registro                                                                                                        |
| ------------------------ | --------------------------------------------------------------------------------------------------------------- |
| Herramienta y versión | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar |
| Técnica(s) de prompting | Descomposición, formato de salida                                                                              |
| Objetivo del prompt      | Revisar flujo Git y commits mínimos                                                                            |
| Evidencia del resultado  | Artefactos existentes en `notebooks/`, `reports/` y `README.md`; adjuntar el commit exacto después de versionar |

```text
Actúa como tutor de Git. Para la rama feature/analytical-report del proyecto, proporciona una secuencia segura de comandos para:
- actualizar develop;
- crear la rama;
- hacer los commits mínimos;
- verificar el estado;
- fusionar con develop;
- fusionar develop con main;
- crear y publicar la etiqueta v1.0.0.

Usa comandos compatibles con Git de línea de comandos y no incluyas reset --hard ni operaciones destructivas.
Indica qué comprobar después de cada fusion.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes. Antes de cualquier fusión debe verificarse el estado del repositorio y el notebook debe ejecutarse completo.

---

## 10. Sustentación

**Prompt 1**

| Campo                    | Registro                                                                                                        |
| ------------------------ | --------------------------------------------------------------------------------------------------------------- |
| Herramienta y versión | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar |
| Técnica(s) de prompting | Rol o persona, formato de salida, restricciones                                                                 |
| Objetivo del prompt      | Diseñar la presentación de 8 a 10 minutos                                                                     |
| Evidencia del resultado  | Artefactos existentes en `notebooks/`, `reports/` y `README.md`; adjuntar el commit exacto después de versionar |

```text
Actúa como instructor técnico y diseña una presentación de 8 a 10 minutos con 5 a 8 diapositivas.

Organiza las diapositivas alrededor de:
- problema y pregunta;
- datos y preparación;
- dos o tres visualizaciones clave;
- respuesta y recomendaciones;
- limitaciones;
- ejemplo de prompt y verificación.

Para cada diapositiva indica: mensaje principal, contenido, evidencia que debe mostrarse y cifra máxima que puede aparecer.
No inventes cifras ni visualizaciones que todavía no existan.
Incluye una diapositiva final con las limitaciones de asociación descriptiva y ausencia de ventana real de 30 días.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes. Las cifras deben existir en el notebook y el aprendiz debe poder explicar el código utilizado.

**Prompt 2**

| Campo                    | Registro                                                                                                        |
| ------------------------ | --------------------------------------------------------------------------------------------------------------- |
| Herramienta y versión | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar |
| Técnica(s) de prompting | Rol o persona, generación de alternativas, autoverificación                                                   |
| Objetivo del prompt      | Practicar preguntas probables del instructor                                                                    |
| Evidencia del resultado  | Artefactos existentes en `notebooks/`, `reports/` y `README.md`; adjuntar el commit exacto después de versionar |

```text
Actúa como instructor que revisa EV09 y formula preguntas difíciles sobre:
- por qué no se combinaron los datasets;
- por qué una variable está categorizada de cierta forma;
- cómo se calculó una tasa de churn;
- qué parte fue generada con IA;
- qué limitaciones tiene el análisis.

Formula diez preguntas y, para cada una, indica qué evidencia del repositorio debe usarse en la respuesta.
No respondas las preguntas por mí; solo prepara la guía de práctica.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes. Deben ensayarse las respuestas explicando código y cifras sin leer información inventada.

---

## 11. Depuración y corrección de errores

**Prompt 1**

| Campo                    | Registro                                                                                                        |
| ------------------------ | --------------------------------------------------------------------------------------------------------------- |
| Herramienta y versión | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar |
| Técnica(s) de prompting | Delimitadores, contexto estructurado, restricciones                                                             |
| Objetivo del prompt      | Diagnosticar un error real de ejecución                                                                        |
| Evidencia del resultado  | Artefactos existentes en `notebooks/`, `reports/` y `README.md`; adjuntar el commit exacto después de versionar |

```text
Soy aprendiz de ciencia de datos y debo corregir un error del notebook.

Código afectado:
<pegar código exacto>

Mensaje de error:
<pegar traceback completo>

Entorno:
- Windows;
- Python del entorno .venv;
- Pandas y Matplotlib instalados.

Diagnostica la causa probable, explica la corrección paso a paso y devuelve el código corregido.
No sugieras instalar paquetes sin comprobar primero si faltan.
No cambies rutas ni nombres de columnas sin justificar.
Después indica cómo verificar que el error quedó resuelto.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes con el traceback real. Debe ejecutarse la celda corregida y reiniciarse el kernel si fue necesario.

**Prompt 2**

| Campo                    | Registro                                                                                                        |
| ------------------------ | --------------------------------------------------------------------------------------------------------------- |
| Herramienta y versión | Copilot SDK en VS Code; modelo exacto mostrado por la interfaz por completar |
| Técnica(s) de prompting | Autoverificación, refinamiento iterativo                                                                       |
| Objetivo del prompt      | Corregir una cifra o gráfica inconsistente                                                                     |
| Evidencia del resultado  | Artefactos existentes en `notebooks/`, `reports/` y `README.md`; adjuntar el commit exacto después de versionar |

```text
Compara los siguientes datos:

<cifra o resultado del informe>
<cifra o salida del notebook>
<nombre de la figura>

Indica si existe una inconsistencia, cuál es su posible causa y qué debe cambiarse.
No redondees ni corrijas manualmente sin rastrear el cálculo.
Devuelve una lista de comprobaciones y el código mínimo para reproducir la cifra.
```

**Verificación y ajustes:** verificación basada en los artefactos existentes. Cada discrepancia debe resolverse desde el cálculo fuente y no modificando el informe por separado.

---

## 12. Resumen y reflexión sobre el uso de la IA

### 12.1 Técnicas usadas por apartado

| Apartado                | Zero-shot | Few-shot | Rol | Contexto | Formato | Delimitadores | Restricciones | Paso a paso | Encadenamiento | Iterativo | Autoverificación | Alternativas |
| ----------------------- | --------- | -------: | --: | -------: | ------: | ------------: | ------------: | ----------: | -------------: | --------: | ----------------: | -----------: |
| 1. Planteamiento        |           |          |   X |        X |       X |               |             X |             |              X |         X |                 X |              |
| 2. Diccionario          |           |          |     |        X |       X |             X |             X |             |                |           |                 X |              |
| 3. Carga y validación  |           |          |   X |        X |       X |               |             X |             |                |           |                   |              |
| 4. Análisis univariado |           |          |     |        X |       X |               |             X |             |              X |           |                 X |            X |
| 5. Análisis bivariado  |           |          |   X |        X |       X |               |             X |           X |              X |           |                 X |              |
| 6. Visualización       |           |        X |     |        X |       X |               |             X |             |                |         X |                 X |            X |
| 7. Hallazgos            |           |        X |   X |        X |       X |             X |             X |             |              X |         X |                 X |              |
| 8. Informe              |           |          |   X |        X |       X |             X |             X |             |                |         X |                 X |              |
| 9. Repositorio          |           |          |   X |        X |       X |               |             X |             |              X |           |                   |              |
| 10. Sustentación       |           |          |   X |        X |       X |               |             X |             |                |         X |                 X |            X |
| 11. Depuración         |           |          |     |        X |       X |             X |             X |           X |                |         X |                 X |              |

### 12.2 Errores de la IA que detectaste

Registro de un error observado durante la construcción reproducible.

| Apartado               | Qué respondió mal la IA                                                          | Cómo lo detectaste                                                      | Cómo lo corregiste                                                                                                                  |
| ---------------------- | ---------------------------------------------------------------------------------- | ------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------ |
| 11. Depuración        | La ejecución de `nbconvert` inició con un kernel global que no tenía Matplotlib | El traceback mostró `ModuleNotFoundError: No module named 'matplotlib'` | Registré el entorno `.venv` como kernel `proyecto-churn` y ejecuté otra vez con `--ExecutePreprocessor.kernel_name=proyecto-churn` |
| 3. Carga y validación | Al principio no se confirmó cuál kernel usaría el notebook                      | Se ejecutó el cuaderno desde el entorno global de Jupyter               | Se dejó explícito el kernelspec `Python (proyecto-churn)` y se hizo una ejecución completa                                        |
| 12. Verificación      | Las primeras cifras podían parecer inventadas si no se comprobaban                | Se recalcularon desde los Parquet con Pandas                             | Se usaron únicamente tasas, medias, rangos y correlaciones reproducibles                                                            |

### 12.3 Reflexión final

1. **¿En qué apartados te ayudó más la IA y por qué?** La IA fue más útil para estructurar el notebook, organizar las visualizaciones, revisar el informe y preparar la presentación. El apoyo fue valioso porque convirtió requisitos técnicos en una secuencia de trabajo clara, pero las cifras y conclusiones tuvieron que verificarse desde los datos.

2. **¿Qué técnica de prompting te dio mejores resultados? Da un ejemplo de cómo cambió la respuesta al aplicarla.** El contexto estructurado combinado con restricciones produjo mejores resultados. Por ejemplo, al indicar las columnas reales, las formas de los datasets y la prohibición de inventar cifras, la respuesta quedó limitada a tablas y operaciones reproducibles en Pandas.

3. **¿Qué decisiones del proyecto tomaste tú y no la IA?** Yo decidí no combinar los datasets, conservar los registros con cero minutos diurnos y documentar las limitaciones del análisis. También decidí que las asociaciones no podían presentarse como causalidad ni como una predicción validada.

4. **¿Qué aprendiste sobre la forma de pedirle cosas a un asistente de IA?** Aprendí que los prompts deben incluir columnas reales, resultados verificables, restricciones y formato de salida. También aprendí que pedir una interpretación sin entregar los resultados puede producir conclusiones inventadas.

### 12.4 Declaración de uso responsable

Declaro que los prompts registrados en esta bitácora son los que usaré o usé realmente. Verificaré el código, las cifras y las referencias generadas con IA, y podré explicar cada parte del proyecto durante la sustentación.

**Nombre del aprendiz:** Nicolás Muñoz Hernández  
**Fecha:** 2 de diciembre de 2026
