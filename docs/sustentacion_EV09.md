# Guion de sustentación EV09

Duración objetivo: 8 a 10 minutos.

## Diapositiva 1 — Portada

Presenta el nombre del proyecto, tu nombre, la ficha y el código EV09.

## Diapositiva 2 — Problema y pregunta

Explica que el problema es anticipar la cancelación de suscripciones y que la pregunta analítica combina uso, interacción y soporte.

Aclara que los datos no tienen una ventana uniforme de primeros 30 días. Por eso el alcance se ajustó a variables acumuladas disponibles.

## Diapositiva 3 — Datos y preparación

- Suscripción: 2.800 filas y 19 columnas procesadas.
- Telco: 4.250 filas y 28 columnas procesadas.
- No hay duplicados ni nulos.
- `churn` se normalizó a 0/1.
- Los datos no se combinaron porque no comparten llave ni representan la misma población.

## Diapositiva 4 — Hallazgos de suscripción

- Uso bajo: 399 cancelaciones de 523 clientes, 76,3 %.
- Uso medio: 575 de 1.100, 52,3 %.
- Uso alto: 631 de 1.177, 53,6 %.
- Recencia de 30 a 60 días: 925 cancelaciones de 1.401, 66,0 %.
- Recencia de 0 a 14 días: 297 de 709, 41,9 %.

No presentes estos resultados como causalidad.

## Diapositiva 5 — Tickets y pagos

- 6 a 8 tickets: 603 cancelaciones de 924, 65,3 %.
- 0 a 2 tickets: 490 de 994, 49,3 %.
- 2 a 5 fallos de pago: 1.231 de 1.862, 66,1 %.
- 0 a 1 fallos: 374 de 938, 39,9 %.

## Diapositiva 6 — Hallazgos Telco

- 4 o más llamadas al servicio: 170 cancelaciones de 335, 50,7 %.
- 0 a 1 llamadas: 263 de 2.410, 10,9 %.
- 2 a 3 llamadas: 165 de 1.505, 11,0 %.
- Uso diurno alto: 207 de 423, 48,9 %.

## Diapositiva 7 — Respuesta y recomendaciones

Explica que los datos muestran asociaciones, no causalidad.

Recomendaciones:

1. Seguimiento preventivo por bajo uso e inactividad.
2. Revisión prioritaria de clientes con muchos tickets o llamadas.
3. Mejora del proceso de cobro.
4. Captura de eventos diarios para construir una ventana real de 30 días.
5. Validación fuera de la muestra antes de desplegar reglas.

## Diapositiva 8 — Uso responsable de la IA

Explica un ejemplo de prompt con contexto estructurado y restricciones. Indica que verificaste las cifras con Pandas, ejecutaste el notebook y corregiste un error de kernel durante la ejecución.

## Preguntas probables del instructor

**¿Por qué no combinaste los datasets?** Porque no comparten una llave ni representan la misma población; una unión sería artificial.

**¿Cómo calculaste el churn por grupo?** Como la suma de `churn` dividida por el número de clientes del grupo. Con churn normalizado a 0/1, equivale a la media de cada grupo.

**¿Qué parte fue hecha por IA?** La IA apoyó la estructuración del código, los formatos de salida, la redacción y la presentación. Las columnas, cifras, gráficas y decisiones fueron verificadas por el aprendiz.

**¿Puedes explicar una correlación?** La correlación es descriptiva. Por ejemplo, las llamadas de servicio y el churn tuvieron una correlación de 0,221; no demuestra causalidad.

**¿Por qué no afirmas predicción?** Porque no se hizo separación entrenamiento/prueba ni validación de un modelo predictivo, y no existe una ventana temporal uniforme de 30 días.
