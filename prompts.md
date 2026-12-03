# Bitácora de prompts — EV09

**Evidencia:** GA1-220501094-01-AA1-EV09  
**Aprendiz:** Nicolás Muñoz Hernández · **Ficha:** 3223873  
**Proyecto:** Churn en plataformas digitales  
**Repositorio:** https://github.com/nicolasmunosh/proyecto-churn

> **Integridad de la bitácora:** esta versión separa los mensajes literales que aparecen en la conversación de las plantillas sugeridas. Los textos marcados como “plantilla” no son evidencia de que se hayan enviado. No se deben contar como prompts usados hasta copiarlos en el asistente y registrar el resultado y la verificación. El primer pedido del aprendiz solicitó prompts ficticios; por eso no se presentan esos ejemplos como conversaciones reales.

## 1. Asistentes y modelos

| Herramienta | Modelos mostrados durante esta sesión |
|---|---|
| Copilot SDK en VS Code | `mai-code-2-flash` y, tras el cambio de modelo, `gpt-6-luna` |

## 2. Ficha del proyecto

| Campo | Registro |
|---|---|
| Nombre | Churn en plataformas digitales |
| Pregunta analítica | ¿Qué patrones de interacción, frecuencia de uso y nivel de soporte técnico en los primeros 30 días permiten predecir el riesgo de cancelación? |
| Tipo de análisis realizado | Descriptivo |
| Alcance | No existe una ventana uniforme de 30 días ni se entrenó y validó un modelo predictivo. Se analizaron las variables acumuladas disponibles. |

## 3. Registro de interacciones reales disponibles

Los siguientes son mensajes reales del aprendiz en esta conversación. Algunos fueron solicitudes generales que dieron lugar a varios artefactos; no representan once consultas independientes.

| Apartado(s) apoyados | Prompt literal del aprendiz | Evidencia observable | Verificación |
|---|---|---|---|
| Inicio y organización | “necesito realiza esta actividad evo 9 y necesito que me realices los promt que sea fiticios pero que sea vea que fueron creados con logica y si necesitas mas contexto me dices o que esto es ncesario” | Actividad EV09 y proyecto del repositorio | Se usó como contexto para preparar el proyecto. Los prompts de ejemplo se identifican aquí como plantillas, no como uso real. |
| 1–8: análisis y entrega | “entonces comienza con los resultados para completar la actividad evo9” | [analytical_report.ipynb](notebooks/analytical_report.ipynb), [analytical_report.md](reports/analytical_report.md), [data_dictionary.md](reports/data_dictionary.md) y [figures/](reports/figures/) | Las cifras se recalcularon desde los Parquet; el notebook se ejecutó completo. |
| 9–10: publicación y sustentación | “lo que falta me das el los commit con el paso a paso y tambien dame el comando para yo pegalo en la terminal yo mismo ya lo que falta lo puedes realizar detallamente con la avtividad - Etiqueta `v1.0.0`.” | Historial Git local, [EV09_sustentacion.pptx](reports/EV09_sustentacion.pptx) y [sustentacion_EV09.md](docs/sustentacion_EV09.md) | La rama y etiqueta se verificaron con los comandos compartidos por el aprendiz; la etiqueta `v1.0.0` aparece en remoto según la salida presentada. |
| Corrección del informe | “puedes completar la estructura que pide la evo9 detalladamente” | [analytical_report.pdf](reports/analytical_report.pdf) y [data_dictionary.md](reports/data_dictionary.md) | Se verificó que el diccionario incluya todas las columnas procesadas y que el PDF contenga imágenes. |
| 11: depuración Git | “Pasted text #1 que paso ahi en el crear y publicar” seguido por la salida de terminal | Error al pegar juntos `git push origin main` y `git tag -a ...`; después se creó y publicó la etiqueta | El aprendiz separó los comandos y comprobó `git ls-remote --tags origin v1.0.0`. |

## 4. Cobertura de los apartados de prompting

La actividad exige registrar de 1 a 3 prompts por apartado y que sean los utilizados realmente. La conversación disponible contiene solicitudes generales, no once prompts específicos e independientes. Por honestidad, los prompts de ejemplo de versiones anteriores **no se declaran como usados**. Si el instructor exige evidencia literal individual por apartado, el aprendiz debe ejecutar las plantillas de la sección 5 y sustituirlas por el texto exacto que envió.

| Apartado | Prompt literal documentado | Evidencia actual |
|---|---|---|
| 1. Planteamiento | Solicitud general: “entonces comienza con los resultados para completar la actividad evo9” | Subpreguntas en `reports/analytical_report.md`, sección 3 |
| 2. Diccionario y verificación | La misma solicitud general, con la guía EV09 y el repositorio como contexto | `reports/data_dictionary.md`; 47 columnas verificadas |
| 3. Carga y validación | La misma solicitud general, con los archivos del proyecto | Notebook ejecutado con el kernel `proyecto-churn` |
| 4. Análisis univariado | La misma solicitud general y los requisitos de EV09 adjuntos | Salidas `describe()` y frecuencias en el notebook |
| 5. Análisis bivariado | La misma solicitud general y los requisitos de EV09 adjuntos | Tablas de tasas y correlaciones en el notebook |
| 6. Visualización | La misma solicitud general y el requisito de visualización de EV09 | Ocho figuras en `reports/figures/`; incluidas en el informe |
| 7. Hallazgos | La misma solicitud general y los resultados calculados | Secciones 7–9 del informe |
| 8. Informe | La misma solicitud general y la estructura de informe adjunta | `reports/analytical_report.md` y PDF |
| 9. Versionamiento | Solicitud real sobre commits, publicación y etiqueta, citada en la sección 3 | Historial Git y etiqueta publicada |
| 10. Sustentación | Solicitud real sobre completar EV09, citada en la sección 3 | PPTX y guion de sustentación |
| 11. Depuración | “Pasted text #1 que paso ahi en el crear y publicar”, con la salida real de Git | Separación de comandos; tag creado y visible en remoto |

## 5. Plantillas sugeridas — todavía no cuentan como evidencia

Copiar cada prompt en el asistente elegido, aportar únicamente datos no sensibles, conservar la respuesta y reemplazar este bloque por el prompt literal enviado junto con la verificación propia.

### 5.1 Planteamiento

```text
Actúa como analista de datos. Mi pregunta es: «¿Qué patrones de interacción, frecuencia de uso y nivel de soporte técnico en los primeros 30 días permiten predecir el riesgo de cancelación?». Los datos procesados contienen dos datasets separados y no tienen una ventana uniforme de 30 días. Propón 3 o 4 subpreguntas descriptivas que puedan responderse con uso semanal, días desde el último inicio, tickets, fallos de pago, llamadas de servicio y churn. Para cada una indica columnas, operación de Pandas y gráfico. No afirmes causalidad ni predicción validada.
```

### 5.2 Diccionario de datos

```text
Con las columnas y dtypes que pego a continuación, crea un diccionario con variable, descripción, tipo Pandas, tipo estadístico y unidad. No inventes unidades: marca «no documentada» cuando la fuente no la especifique. Verifica que todas las columnas aparezcan exactamente una vez por dataset.
<pegar aquí df.dtypes y nombres de columnas reales>
```

### 5.3 Carga y validación

```text
Escribe una celda para cargar los Parquet de data/processed usando rutas relativas desde notebooks/. Muestra shape, dtypes e info(); verifica las filas esperadas (2800 y 4250), las columnas y nulos. Usa solo Pandas y explica cómo ejecutar la celda con el kernel del entorno del proyecto.
```

### 5.4 Análisis univariado

```text
Con los DataFrames cargados, crea código de Pandas para calcular describe() en las variables cuantitativas relevantes y value_counts() con frecuencias relativas en las categóricas. Añade una interpretación breve solo después de ver las salidas; no inventes cifras.
```

### 5.5 Análisis bivariado

```text
Calcula con groupby() el número de clientes, cancelaciones y tasa de churn para cada grupo real de uso, recencia, tickets, fallos de pago, llamadas de servicio y uso diurno. No combines los datasets. Sugiere una comprobación para asegurar que la tasa es media de churn 0/1 y no una cifra inventada.
```

### 5.6 Visualización

```text
Usando los resultados reales de las tablas, genera al menos cinco gráficas y tres tipos diferentes. Cada figura debe tener título, etiquetas y unidades, guardarse en reports/figures/ con nombre en inglés y acompañarse de una interpretación. No uses una serie temporal si no existe una fecha con frecuencia válida.
```

### 5.7 Hallazgos y recomendaciones

```text
Usa únicamente estas tablas reales:
<pegar resultados del notebook>
Redacta 3 a 5 hallazgos con evidencia e implicación y al menos 3 recomendaciones accionables. Identifica límites de cobertura y calidad. No inventes valores, no afirmes causalidad y no llames «predicción» a una asociación descriptiva.
```

### 5.8 Informe analítico

```text
Organiza un informe EV09 con portada, resumen ejecutivo, contexto, datos, metodología, resultados, respuesta y hallazgos, recomendaciones, limitaciones y referencias APA 7. Integra solo cifras que aparecen en las salidas del notebook. Indica si alguna referencia no se puede verificar y no la inventes.
```

### 5.9 Repositorio y versionamiento

```text
Revisa esta estructura y estado de Git:
<pegar git status, git branch y git log>
Propón comandos no destructivos para versionar el trabajo EV09. Separa cada comando y explica cómo verificar rama, commit, fusión y etiqueta. No uses reset --hard ni sobrescribas una etiqueta ya publicada sin autorización.
```

### 5.10 Sustentación

```text
Con estos resultados verificados y limitaciones, diseña una sustentación de 8 a 10 minutos en 5 a 8 diapositivas. Para cada diapositiva indica mensaje central, evidencia a mostrar y transición. Añade preguntas probables sobre el código, las cifras, la decisión de no combinar datasets y el uso de IA. No inventes resultados.
```

### 5.11 Depuración

```text
Ayúdame a diagnosticar este error sin cambiar otras partes del proyecto.
Comando o código exacto:
<pegarlo>
Mensaje de error completo:
<pegar traceback o salida>
Explica la causa y da la corrección mínima. Indica qué comando debo ejecutar para verificarla.
```

## 6. Técnicas de prompting aplicadas y por aplicar

En las solicitudes reales se aportó contexto del repositorio y de la guía EV09; durante el trabajo se iteró sobre los resultados y se ejecutaron verificaciones.

| Técnica del catálogo | Estado |
|---|---|
| Contexto estructurado | Aplicada: se proporcionaron la guía EV09, el README y los datasets procesados disponibles en el proyecto. |
| Formato de salida | Aplicada: la actividad y las solicitudes definieron los artefactos requeridos (notebook, informe, PDF, figuras y presentación). |
| Restricciones | Aplicada: el alcance se limitó a columnas reales; se evitó inventar cifras y afirmar causalidad o predicción validada. |
| Descomposición o encadenamiento de prompts | Aplicada: el trabajo se solicitó por etapas —resultados, versionamiento y correcciones— usando el contexto anterior. |
| Refinamiento iterativo | Aplicada: se realizaron solicitudes sucesivas de completar resultados, revisar estructura y corregir el informe. |
| Autoverificación | Aplicada por ejecución del notebook y contraste de cifras contra Pandas. |
| Rol, delimitadores, few-shot, zero-shot, paso a paso y alternativas | No se registran como aplicadas en las solicitudes reales documentadas. |

## 7. Verificaciones observables

- Notebook ejecutado de principio a fin con el kernel `proyecto-churn`.
- Estadísticas y tasas recalculadas directamente desde `subscription_features.parquet` y `telco_features.parquet`.
- Diccionario cotejado con las 19 columnas de suscripción y 28 de Telco.
- PDF regenerado con las ocho figuras incrustadas.
- Etiqueta `v1.0.0` publicada, de acuerdo con la salida de `git ls-remote --tags origin v1.0.0` compartida por el aprendiz.

## 8. Error de IA o entorno detectado

| Error observado | Cómo se detectó | Corrección y verificación |
|---|---|---|
| La primera ejecución del notebook usó un kernel global sin Matplotlib. | `ModuleNotFoundError: No module named 'matplotlib'`. | Se registró el kernel del entorno `.venv` como `proyecto-churn` y se volvió a ejecutar el notebook completo con ese kernel. |
| Se pegaron en una sola línea el `git push origin main` y el comando `git tag -a ...`. | Git informó `unknown switch 'a'`; luego el push de la etiqueta indicó que no existía el refspec. | Se ejecutaron los comandos por separado, se publicó `main`, se creó la etiqueta y se verificó en remoto. |

## 9. Reflexión — borrador para que el aprendiz revise y personalice

La IA me ayudó a organizar el análisis, generar una estructura de informe y preparar visualizaciones. El contexto del proyecto y la guía de la actividad ayudaron a mantener el trabajo dentro de las columnas disponibles. Tuve que revisar las cifras con Pandas y corregir un problema de selección del kernel. Decidí no combinar los datasets porque no comparten llave ni población; también limité las conclusiones a asociaciones descriptivas, ya que no hay una ventana de 30 días ni un modelo validado. Aprendí que una respuesta útil requiere contexto, límites claros y verificación independiente.

> Reescribe este borrador con tu propia experiencia antes de firmar la declaración final.

## 10. Declaración del aprendiz

Completar solo cuando todos los prompts que se quieran contabilizar sean literales, estén respaldados por evidencia y el aprendiz haya revisado la reflexión:

**Nombre:** Nicolás Muñoz Hernández  
**Fecha:** ____________________  
**Declaración:** Confirmo que los prompts marcados como usados son los que envié realmente, que verifiqué los resultados y que puedo explicar el código y las cifras durante la sustentación.
