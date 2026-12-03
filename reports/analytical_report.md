# Informe analítico: churn en plataformas digitales

**Evidencia:** GA1-220501094-01-AA1-EV09

**Aprendiz:** Nicolás Muñoz Hernández  
**Programa:** Tecnólogo en Análisis y Desarrollo de Software  
**Ficha:** 3223873  
**Fecha:** 2 de diciembre de 2026

## 1. Portada

Este informe presenta el análisis descriptivo y visual de dos datasets procesados con 2.800 registros de suscripción y 4.250 registros de telecomunicaciones.

## 2. Resumen ejecutivo

La pregunta analítica fue: *¿Qué patrones de interacción, frecuencia de uso y nivel de soporte técnico en los primeros 30 días permiten predecir el riesgo de cancelación?* La evidencia disponible no permite validar una predicción ni medir una ventana real de 30 días. Sí permite identificar asociaciones descriptivas: en suscripciones, el uso bajo alcanza **76,3 %** de churn frente a **52,3 %** y **53,6 %** en los grupos medio y alto; la recencia de 30 a 60 días llega a **66,0 %** frente a **41,9 %** en 0 a 14 días; y 2 a 5 fallos de pago llegan a **66,1 %** frente a **39,9 %** con 0 a 1 fallos.

En Telco, 4 o más llamadas de servicio alcanzan **50,7 %** de churn frente a cerca de **10,9 %** en los grupos de 0 a 1 y 2 a 3 llamadas. El uso diurno alto supera el 48,9 %. Se recomienda priorizar seguimiento por uso bajo, inactividad prolongada, tickets o llamadas acumuladas y fallos de pago, sin presentar estas asociaciones como causalidad.

## 3. Contexto y pregunta analítica

El proyecto busca convertir datos sobre clientes en hallazgos útiles para una estrategia de retención. Las subpreguntas fueron:

1. ¿Cómo cambia la cancelación según el uso semanal y los días desde el último inicio de sesión?
2. ¿Cómo se relaciona el churn con los tickets de soporte y los fallos de pago?
3. ¿Cómo cambia el churn según las llamadas al servicio al cliente y el uso diurno?
4. ¿Qué diferencias existen entre los dos datasets sin combinarlos?

El análisis es **descriptivo**: describe asociaciones y diferencias de tasa, pero no valida causalidad ni un modelo predictivo.

## 4. Datos

### 4.1 Fuentes

- Suscripción SaaS sintético: 2.800 filas y 19 columnas procesadas; fuente Kaggle de Jaykumar Joshi (2026).
- Telco: 4.250 filas y 28 columnas procesadas; fuente de referencia Kaggle Notebook de `mustafaoz158` (2025), que indica usar el dataset Telco Customer Churn.
- Los datos procesados se conservaron por separado porque no comparten llave ni representan una misma población.

### 4.2 Preparación y calidad

Se verificaron 0 duplicados exactos y 0 nulos en los archivos originales. Se normalizó `churn` a 0/1, `signup_date` se convirtió a fecha, se conservaron banderas de calidad y se eliminaron variables redundantes. Dos registros de Telco tienen cero minutos diurnos y se conservaron con la bandera `zero_day_usage`. El dataset sintético de suscripción presenta inconsistencia entre `tenure_months` y `signup_date`.

### 4.3 Diccionario de datos

### Suscripción SaaS

| Variable | Descripción | Tipo Pandas | Tipo estadístico | Unidad |
|---|---|---|---|---|
| `user_id` | Identificador del usuario | `int16` | Nominal | Identificador |
| `signup_date` | Fecha de registro | `datetime64[us]` | Temporal | Fecha |
| `plan_type` | Plan contratado | `category` | Ordinal | Categoría |
| `avg_weekly_usage_hours` | Promedio de uso semanal | `float64` | Continua | Horas por semana |
| `support_tickets` | Cantidad acumulada de tickets de soporte | `int8` | Discreta | Tickets |
| `payment_failures` | Cantidad de fallos de pago | `int8` | Discreta | Fallos |
| `tenure_months` | Antigüedad reportada de la suscripción | `int8` | Discreta | Meses |
| `last_login_days_ago` | Días desde el último inicio de sesión | `int8` | Discreta | Días |
| `churn` | Indicador de cancelación | `int8` | Nominal binaria | 0 = no, 1 = sí |
| `usage_group` | Grupo ordinal de uso semanal | `category` | Ordinal | Categoría |
| `tickets_group` | Grupo ordinal de cantidad de tickets | `category` | Ordinal | Categoría |
| `payment_group` | Grupo ordinal de fallos de pago | `category` | Ordinal | Categoría |
| `recency_group` | Grupo ordinal de días desde el último inicio | `category` | Ordinal | Categoría |
| `flag_low_usage` | Indicador de uso bajo | `int8` | Nominal binaria | 0/1 |
| `flag_many_tickets` | Indicador de muchos tickets | `int8` | Nominal binaria | 0/1 |
| `flag_payment_failures` | Indicador de fallos de pago | `int8` | Nominal binaria | 0/1 |
| `flag_inactive` | Indicador de inactividad | `int8` | Nominal binaria | 0/1 |
| `risk_flags` | Cantidad de indicadores de riesgo activados | `int8` | Discreta | Indicadores |
| `risk_level` | Nivel ordinal de riesgo construido | `category` | Ordinal | Categoría |

### Telco

| Variable | Descripción | Tipo Pandas | Tipo estadístico | Unidad |
|---|---|---|---|---|
| `customer_id` | Identificador del cliente | `str` | Nominal | Identificador |
| `state` | Estado asociado al cliente | `category` | Nominal | Código de estado |
| `account_length` | Antigüedad reportada de la cuenta | `int16` | Discreta | Unidad original no documentada |
| `area_code` | Código de área telefónica | `category` | Nominal | Código |
| `international_plan` | Indicador de plan internacional | `int8` | Nominal binaria | 0/1 |
| `voice_mail_plan` | Indicador de plan de buzón de voz | `int8` | Nominal binaria | 0/1 |
| `number_vmail_messages` | Cantidad de mensajes de voz | `int16` | Discreta | Mensajes |
| `total_day_minutes` | Minutos de uso diurno | `float64` | Continua | Minutos |
| `total_day_calls` | Llamadas diurnas | `int16` | Discreta | Llamadas |
| `total_eve_minutes` | Minutos de uso vespertino | `float64` | Continua | Minutos |
| `total_eve_calls` | Llamadas vespertinas | `int16` | Discreta | Llamadas |
| `total_night_minutes` | Minutos de uso nocturno | `float64` | Continua | Minutos |
| `total_night_calls` | Llamadas nocturnas | `int16` | Discreta | Llamadas |
| `total_intl_minutes` | Minutos de uso internacional | `float64` | Continua | Minutos |
| `total_intl_calls` | Llamadas internacionales | `int16` | Discreta | Llamadas |
| `number_customer_service_calls` | Llamadas al servicio al cliente | `int8` | Discreta | Llamadas |
| `churn` | Indicador de cancelación | `int8` | Nominal binaria | 0 = no, 1 = sí |
| `service_calls_group` | Grupo ordinal de llamadas al servicio | `category` | Ordinal | Categoría |
| `day_usage_group` | Grupo ordinal de minutos diurnos | `category` | Ordinal | Categoría |
| `flag_intl_plan` | Indicador de plan internacional | `int8` | Nominal binaria | 0/1 |
| `flag_many_calls` | Indicador de muchas llamadas al servicio | `int8` | Nominal binaria | 0/1 |
| `flag_high_day_usage` | Indicador de uso diurno alto | `int8` | Nominal binaria | 0/1 |
| `risk_flags` | Cantidad de indicadores de riesgo activados | `int8` | Discreta | Indicadores |
| `risk_level` | Nivel ordinal de riesgo construido | `category` | Ordinal | Categoría |
| `total_minutes` | Suma de minutos de todas las franjas | `float64` | Continua | Minutos |
| `total_calls` | Suma de llamadas de todas las franjas | `int16` | Discreta | Llamadas |
| `total_charge` | Cargo total derivado | `float64` | Continua | Unidad monetaria no documentada |
| `zero_day_usage` | Indicador de cero minutos diurnos | `int8` | Nominal binaria | 0/1 |

## 5. Metodología

Se utilizaron Pandas para carga, `describe()`, frecuencias, `groupby()`, agregaciones y correlaciones; Matplotlib para las figuras; y rutas relativas para reproducibilidad. Las tasas de churn se calcularon como la media de la variable binaria 1/0 dentro de cada grupo. No se realizaron modelos ni pruebas de predicción.

La inteligencia artificial se utilizó como apoyo para estructurar código, figuras e interpretación. Todas las cifras fueron recalculadas y contrastadas con las tablas y salidas del notebook.

## 6. Resultados

### 6.1 Análisis univariado

La tasa de churn en suscripciones fue **57,32 %**: 1.605 cancelaciones sobre 2.800 clientes. El uso semanal promedio fue **12,89 horas**, con mediana de **12,80 horas** y rango de 0,50 a 25 horas.

![Uso semanal](figures/subscription_weekly_usage_histogram.png)

**Figura 1.** Distribución del uso semanal. La media es 12,89 horas y la mediana 12,80 horas; la distribución presenta clientes en todo el rango observado.

El último inicio de sesión tiene promedio de 30 días, mediana de 30 días y rango de 0 a 60 días. Los tickets promedian 3,89 y los fallos de pago 2,49.

### 6.2 Uso semanal y churn

![Churn por uso](figures/subscription_usage_churn_bars.png)

**Figura 2.** El grupo de uso bajo tuvo 399 cancelaciones de 523 clientes (**76,3 %**). Los grupos medio y alto tuvieron 52,3 % y 53,6 %, respectivamente.

### 6.3 Recencia y churn

![Churn por recencia](figures/subscription_recency_churn_bars.png)

**Figura 3.** El churn aumenta con la recencia: 41,9 % entre 0 y 14 días, 55,5 % entre 15 y 29 días y 66,0 % entre 30 y 60 días.

### 6.4 Tickets de soporte y churn

![Churn por tickets](figures/subscription_support_tickets_bars.png)

**Figura 4.** El grupo con 6 a 8 tickets registró 65,3 % de churn frente a 49,3 % con 0 a 2 tickets y 58,0 % con 3 a 5 tickets.

La tasa de cancelación con 2 a 5 fallos de pago fue **66,1 %**, frente a **39,9 %** con 0 a 1 fallos.

### 6.5 Relación entre uso y recencia

![Relación entre uso y recencia](figures/subscription_usage_vs_recency_scatter.png)

**Figura 5.** El diagrama de dispersión compara uso semanal y días desde el último inicio de sesión. La correlación entre ambas variables fue -0.002, prácticamente nula en estos datos.

### 6.6 Telco

![Churn por llamadas](figures/telco_service_calls_churn_bars.png)

**Figura 6.** El grupo con 4 o más llamadas al servicio al cliente registró 50,7 % de churn frente a 10,9 % y 11,0 % en los grupos con menos llamadas.

![Churn por uso diurno](figures/telco_day_usage_churn_bars.png)

**Figura 7.** El grupo de uso diurno alto registró 48,9 % de churn, frente a 11,9 % en uso bajo y 9,4 % en uso medio.

![Minutos diurnos](figures/telco_day_minutes_boxplot.png)

**Figura 8.** La distribución de minutos diurnos difiere según el estado de churn. La correlación descriptiva entre minutos diurnos y churn fue 0.215.

El rango intercuartílico identificó 25 posibles valores atípicos en `total_day_minutes` y 335 observaciones por encima del límite superior en llamadas a servicio. No se eliminaron: las llamadas altas corresponden al grupo de 4 o más llamadas y son potencialmente informativas para churn. En las cuatro variables cuantitativas principales de suscripción no se detectaron valores fuera de límites IQR (avg_weekly_usage_hours: 0, last_login_days_ago: 0, support_tickets: 0, payment_failures: 0).

Las correlaciones observadas fueron: uso semanal-suscripción y churn -0.104; llamadas de soporte y churn en Telco 0.221; minutos diurnos y churn 0.215; uso semanal y recencia -0.002. Estas magnitudes muestran asociaciones en los datos, no causalidad ni capacidad predictiva probada.

## 7. Respuesta a la pregunta analítica y hallazgos clave

**Respuesta principal:** Los datos muestran asociaciones entre cancelación y baja utilización, mayor inactividad, acumulación de tickets o llamadas de soporte y fallos de pago. Sin embargo, no pueden validar patrones específicos de los primeros 30 días ni afirmar qué variables permiten predecir el riesgo, porque no contienen una ventana temporal uniforme ni un modelo validado.

### Hallazgos

1. **Uso bajo:** 76,3 % de churn frente a 52,3 % y 53,6 % en uso medio y alto; su implicación es priorizar alertas tempranas por baja utilización.
2. **Inactividad:** 66,0 % de churn con 30 a 60 días sin inicio de sesión frente a 41,9 % con 0 a 14 días; su implicación es reforzar campañas de reactivación.
3. **Tickets y fallos de pago:** 65,3 % de churn en clientes con 6 a 8 tickets y 66,1 % en quienes tienen 2 a 5 fallos de pago; su implicación es revisar la resolución de soporte y los procesos de cobro.
4. **Llamadas de servicio en Telco:** 50,7 % de churn con 4 o más llamadas frente a alrededor de 11 % en 0 a 3 llamadas; su implicación es escalar casos recurrentes.
5. **Uso diurno:** el grupo alto superó el 48,9 % de churn; su implicación es investigar si el patrón es específico del grupo o refleja características no medibles.

## 8. Recomendaciones

1. Crear una regla operativa de segmentación por uso bajo, inactividad de 30 días o más y fallos de pago, combinando criterios solo después de validar falsos positivos.
2. Activar seguimiento preventivo para clientes con 6 o más tickets o 4 o más llamadas de servicio, asignando revisión manual y registro de causa.
3. Revisar el proceso de cobro y medios de pago de clientes con dos o más fallos para reducir fricción y riesgo de cancelación.
4. Capturar eventos diarios de los clientes para construir una verdadera ventana de 30 días y evaluar patrones temporales.
5. Validar cada asociación con datos futuros y una separación entre entrenamiento y prueba antes de convertirlas en predicciones.

## 9. Limitaciones y próximos pasos

- Ningún dataset contiene una ventana uniforme de primeros 30 días.
- La suscripción es sintética y presenta desbalance hacia churn (57,32 %).
- Los umbrales de los grupos fueron establecidos mediante los datos disponibles y deben validarse fuera de la muestra.
- Los resultados son asociaciones descriptivas, no causalidad ni predicción.
- No se combinan los datasets por tratarse de poblaciones y llaves distintas.
- Los próximos pasos son crear una vista temporal de eventos, validar umbrales en datos nuevos y probar modelos predictivos solo después de definir una métrica y una separación temporal o aleatoria apropiada.

## 10. Referencias

GitHub. (2026). *GitHub Copilot en Visual Studio Code* [Asistente de inteligencia artificial]. https://github.com/features/copilot

Los modelos mostrados durante las interacciones de esta sesión fueron `mai-code-2-flash` y `gpt-6-luna`. La bitácora distingue los mensajes literales disponibles de los prompts de ejemplo que todavía no se han enviado.

Pandas development team. (2026). *Pandas documentation*. https://pandas.pydata.org/docs/

Matplotlib development team. (2026). *Matplotlib documentation*. https://matplotlib.org/stable/

Joshi, J. (2026, 27 de enero). *Customer Subscription Churn and Usage Patterns* [Conjunto de datos]. Kaggle. https://www.kaggle.com/datasets/jayjoshi37/customer-subscription-churn-and-usage-patterns

mustafaoz158. (2025, 12 de marzo). *Telco Customer Churn Prediction* [Kaggle Notebook]. Kaggle. https://www.kaggle.com/code/mustafaoz158/telco-customer-churn-prediction

**Nota sobre procedencia:** la página de Kaggle de suscripción describe el dataset como sintético y muestra a Jaykumar Joshi como creador. La referencia de Telco es un notebook de Kaggle que declara usar “Telco Customer Churn”; no se encontró una ficha específica del dataset original asociada al archivo local.
