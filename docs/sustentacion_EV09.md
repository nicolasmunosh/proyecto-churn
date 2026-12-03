# Guion de sustentación EV09

**Duración objetivo:** 8–10 minutos, sin contar las preguntas del instructor.

**Apoyo visual:** [presentación EV09](../reports/EV09_sustentacion.pptx). Los extractos de prompts que se leen en la diapositiva 8 corresponden a P01, P05 y P08 de la [bitácora](../prompts.md).

## Diapositiva 1 — Portada (0:35)

Buenos días. Presento el análisis descriptivo de churn en plataformas digitales, correspondiente a EV09. El propósito fue revisar cómo se relacionan el uso y la interacción de los clientes con la cancelación, usando dos datasets analizados por separado. Voy a explicar el alcance, los datos, los resultados principales, las recomendaciones y cómo verifiqué el apoyo de inteligencia artificial.

## Diapositiva 2 — Problema y pregunta (1:05)

La pregunta inicial hablaba de predecir el riesgo durante los primeros 30 días. Al revisar los datos, vimos que no contienen una ventana temporal uniforme para ese periodo. Por eso reformulé la pregunta: ¿qué patrones de interacción, frecuencia de uso y soporte se asocian con el churn en los dos datasets disponibles? El trabajo no construye ni valida un modelo predictivo. Describe tasas por grupos y relaciones observadas; por tanto, los resultados no permiten atribuir causas ni afirmar qué ocurrirá con un cliente individual.

## Diapositiva 3 — Datos y preparación (1:05)

El dataset de suscripción procesado tiene 2.800 filas y 19 columnas; Telco tiene 4.250 filas y 28 columnas. Se revisaron los archivos de entrada y los Parquet procesados: no se encontraron nulos ni duplicados. La variable `churn` se normalizó a 0 y 1, y se conservaron banderas de calidad relevantes. No uní las fuentes: tienen poblaciones y llaves distintas. Para cada dataset calculé las tasas por grupo como la media de `churn`, que equivale a cancelaciones divididas por clientes en ese grupo.

## Diapositiva 4 — Hallazgos de suscripción (1:15)

En uso semanal bajo hubo 399 cancelaciones entre 523 clientes: 76,3 %. En uso medio fueron 575 de 1.100, o 52,3 %; en uso alto, 631 de 1.177, o 53,6 %. La diferencia más marcada aparece entre uso bajo y los otros grupos, pero es una asociación descriptiva. La recencia también muestra una diferencia: entre quienes llevaban de 30 a 60 días desde el último inicio, cancelaron 925 de 1.401, un 66,0 %. En el grupo de 0 a 14 días fueron 297 de 709, un 41,9 %. La figura permite comparar visualmente las tasas de uso; los denominadores ayudan a recordar el tamaño de cada grupo.

## Diapositiva 5 — Tickets y pagos (1:10)

El soporte y los fallos de pago también muestran diferencias. En el grupo de 6 a 8 tickets, hubo 603 cancelaciones de 924 clientes, equivalente a 65,3 %. Con 0 a 2 tickets fueron 490 de 994, o 49,3 %. Para pagos, el grupo con 2 a 5 fallos tuvo 1.231 cancelaciones de 1.862 clientes, el 66,1 %; con 0 a 1 fallo fueron 374 de 938, el 39,9 %. Estos datos sugieren revisar la resolución de tickets y el proceso de cobro, pero no prueban que esas condiciones causen la cancelación.

## Diapositiva 6 — Hallazgos Telco (1:00)

En Telco, el grupo con cuatro o más llamadas al servicio tuvo 170 cancelaciones entre 335 clientes: 50,7 %. En contraste, hubo 263 de 2.410, o 10,9 %, en el grupo de cero a una llamada, y 165 de 1.505, o 11,0 %, con dos a tres llamadas. El uso diurno alto tuvo 207 cancelaciones de 423 clientes, 48,9 %. La diferencia es útil para priorizar una revisión operativa, no para concluir causalidad ni comparar directamente las tasas base de Telco con las del dataset de suscripción.

## Diapositiva 7 — Respuesta, recomendaciones y límites (1:25)

La respuesta a la pregunta es que en estos datos el churn presenta asociaciones con bajo uso, mayor recencia, acumulación de tickets o llamadas y fallos de pago. Recomiendo, primero, probar seguimiento preventivo para clientes con uso bajo o inactividad, y medir los resultados antes de convertirlo en una regla. Segundo, revisar manualmente los casos con seis o más tickets o cuatro o más llamadas. Tercero, revisar el proceso de pago cuando haya dos o más fallos. Como siguiente paso, se deben capturar eventos diarios para construir una ventana real de 30 días y validar umbrales con datos futuros. El dataset de suscripción es sintético; además, los resultados no son causales ni predictivos y la referencia disponible de Telco no es la ficha original del dataset.

## Diapositiva 8 — Prompt, refinamiento y verificación (1:15)

La bitácora permite mostrar una secuencia verificable. En P01, el prompt identificó que no había una ventana uniforme de 30 días y pidió reformular el alcance como análisis descriptivo. En P05 se precisó cómo comparar grupos: calcular clientes, cancelaciones y tasa, e incluir denominadores. En P08 se pidió comprobar que cada cifra del informe tuviera una salida correspondiente en el notebook, además de revisar estructura y referencias. Los fragmentos mostrados son extractos literales; los prompts completos y la evidencia están en `prompts.md`. El notebook analítico quedó con diez celdas de código ejecutadas y sin salidas de error. La IA apoyó el trabajo, pero los resultados y las decisiones se contrastaron con los datos y quedan bajo mi responsabilidad.

## Preguntas probables del instructor

**¿Por qué no analizaste específicamente los primeros 30 días?**

Los datos no registran una ventana temporal uniforme para ese periodo. Sin eventos fechados y comparables no sería válido presentar el resultado como análisis de los primeros 30 días.

**¿Cómo calculaste la tasa de churn por grupo?**

Como cancelaciones divididas por clientes del grupo. Al estar `churn` codificado como 0/1, su media da esa misma tasa. Siempre reporté el denominador junto con la tasa.

**¿Por qué no combinaste suscripción y Telco?**

No comparten una llave ni la misma población. Unirlos produciría una asociación artificial.

**¿El 50,7 % de llamadas demuestra que las llamadas causan churn?**

No. Es una tasa descriptiva del grupo con cuatro o más llamadas. No controla otras variables ni identifica causalidad.

**¿Se validó un modelo predictivo?**

No se entrenó ni evaluó un modelo. El análisis compara tasas y asociaciones descriptivas.

**¿Por qué recomendar acciones si no hay causalidad?**

Son acciones para investigar y validar, no efectos garantizados. Se deben medir con datos futuros antes de convertirlas en políticas.

**¿Qué limitación tiene la fuente Telco?**

La referencia disponible es un Kaggle Notebook que menciona el dataset, no la ficha original asociada al archivo local.
