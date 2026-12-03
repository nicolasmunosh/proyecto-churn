# Informe analítico: churn en plataformas digitales

**Evidencia:** GA1-220501094-01-AA1-EV09

**Aprendiz:** Nicolás Muñoz Hernández  
**Programa:** Tecnólogo en Análisis y Desarrollo de Software  
**Ficha:** 3223873  
**Fecha:** 3 de diciembre de 2026

## 1. Portada

Este informe presenta el análisis descriptivo y visual de dos datasets procesados con 2.800 registros de suscripción y 4.250 registros de telecomunicaciones.

## 2. Resumen ejecutivo

La pregunta analítica reformulada fue: *¿Qué patrones de interacción, frecuencia de uso y soporte se asocian con el churn en los dos datasets disponibles?* Los datos no permiten medir una ventana uniforme de 30 días ni validar una predicción. Sí permiten identificar asociaciones descriptivas: en suscripciones, el uso bajo alcanza **76,3 %** de churn frente a **52,3 %** y **53,6 %** en los grupos medio y alto; la recencia de 30 a 60 días llega a **66,0 %** frente a **41,9 %** en 0 a 14 días; y 2 a 5 fallos de pago llegan a **66,1 %** frente a **39,9 %** con 0 a 1 fallos.

En Telco, 4 o más llamadas de servicio alcanzan **50,7 %** de churn frente a **10,9 %** con 0 a 1 llamadas y **11,0 %** con 2 a 3 llamadas. El uso diurno alto supera el 48,9 %. Se recomienda priorizar seguimiento por uso bajo, inactividad prolongada, tickets o llamadas acumuladas y fallos de pago, sin presentar estas asociaciones como causalidad.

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
- Telco: 4.250 filas y 28 columnas procesadas; se consultó el Kaggle Notebook de `mustafaoz158` (2025), que indica usar el dataset Telco Customer Churn.
- Los datos procesados se conservaron por separado porque no comparten llave ni representan una misma población.

**Nota de procedencia Telco:** la referencia disponible es un notebook de Kaggle, no la ficha original del conjunto de datos. No se encontró una página específica del dataset asociada al archivo local.

### 4.2 Preparación y calidad

Los archivos de entrada registraron 0 duplicados exactos y 0 nulos en la [preparación](../notebooks/data_preparation.ipynb) y el [análisis de calidad](../notebooks/data_quality.ipynb). Los Parquet procesados se volvieron a validar con 0 nulos y 0 duplicados en el [notebook analítico](../notebooks/analytical_report.ipynb). En la preparación, `churn` se normalizó a 0/1, `signup_date` se convirtió a fecha y dos registros Telco con cero minutos diurnos se conservaron con la bandera `zero_day_usage`. El análisis de calidad encontró una correlación de −0,014 entre `tenure_months` y la antigüedad estimada desde `signup_date`, por lo que ambas variables no se consideran equivalentes.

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

Se utilizaron Pandas para carga, `describe()`, frecuencias, `groupby()`, agregaciones y correlaciones (Pandas development team, 2026); Matplotlib para las figuras (Matplotlib development team, 2026); y rutas relativas para reproducibilidad. Las tasas de churn se calcularon como la media de la variable binaria 1/0 dentro de cada grupo. No se realizaron modelos ni pruebas de predicción.

La inteligencia artificial se utilizó como apoyo para estructurar código, figuras e interpretación (GitHub, 2026). Todas las cifras fueron recalculadas y contrastadas con las tablas y salidas de los notebooks de preparación, calidad y análisis.

## 6. Resultados

### 6.1 Análisis univariado

Las salidas de `describe()` están guardadas en el notebook. La tabla resume conteo, media, mediana y rango para las variables cuantitativas relevantes; el conteo es 2.800 para suscripción y 4.250 para Telco.

| Dataset | Variable | Media | Mediana | Rango observado | Unidad |
|---|---|---:|---:|---:|---|
| Suscripción | Uso semanal | 12,89 | 12,80 | 0,50–25,00 | Horas por semana |
| Suscripción | Días desde último inicio | 30,00 | 30,00 | 0–60 | Días |
| Suscripción | Tickets de soporte | 3,89 | 4,00 | 0–8 | Tickets |
| Suscripción | Fallos de pago | 2,49 | 2,00 | 0–5 | Fallos |
| Telco | Antigüedad de cuenta | 100,24 | 100,00 | 1–243 | Unidad no documentada |
| Telco | Llamadas al servicio al cliente | 1,56 | 1,00 | 0–9 | Llamadas |
| Telco | Minutos diurnos | 180,26 | 180,45 | 0–351,50 | Minutos |
| Telco | Minutos totales | 591,22 | 591,60 | 284,30–885,00 | Minutos |
| Telco | Llamadas totales | 304,35 | 305,00 | 191–416 | Llamadas |
| Telco | Cargo total | 59,45 | 59,50 | 22,93–96,15 | Unidad no documentada |

En suscripción, `churn=1` corresponde a 1.605 clientes (57,32 %) y `churn=0` a 1.195 (42,68 %). Los planes fueron Premium: 944 (33,71 %), Standard: 933 (33,32 %) y Basic: 923 (32,96 %).

En Telco, `churn=1` corresponde a 598 clientes (14,07 %) y `churn=0` a 3.652 (85,93 %). El plan internacional fue 0 para 3.854 clientes (90,68 %) y 1 para 396 (9,32 %); el plan de buzón de voz fue 0 para 3.138 (73,84 %) y 1 para 1.112 (26,16 %). El notebook conserva la tabla completa de frecuencias por estado.

![Uso semanal](figures/subscription_weekly_usage_histogram.png)

**Figura 1.** Distribución del uso semanal. La media es 12,89 horas y la mediana 12,80 horas; la distribución presenta clientes en todo el rango observado.

El estado más frecuente fue WV, con 139 clientes (3,27 %), y el menos frecuente fue CA, con 39 (0,92 %). Estas frecuencias y las tablas completas se muestran en las salidas guardadas del notebook.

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

**Figura 5.** El diagrama de dispersión compara uso semanal y días desde el último inicio de sesión. La correlación entre ambas variables fue -0,002, prácticamente nula en estos datos.

### 6.6 Telco

![Churn por llamadas](figures/telco_service_calls_churn_bars.png)

**Figura 6.** El grupo con 4 o más llamadas al servicio al cliente registró 50,7 % de churn frente a 10,9 % y 11,0 % en los grupos con menos llamadas.

![Churn por uso diurno](figures/telco_day_usage_churn_bars.png)

**Figura 7.** El grupo de uso diurno alto registró 48,9 % de churn, frente a 11,9 % en uso bajo y 9,4 % en uso medio.

![Minutos diurnos](figures/telco_day_minutes_boxplot.png)

**Figura 8.** La distribución de minutos diurnos difiere según el estado de churn. La correlación descriptiva entre minutos diurnos y churn fue 0,215.

El rango intercuartílico identificó 25 posibles valores atípicos en `total_day_minutes` y 335 observaciones por encima del límite superior en llamadas a servicio. No se eliminaron: las llamadas altas corresponden al grupo de 4 o más llamadas y son potencialmente informativas para churn. En las cuatro variables cuantitativas principales de suscripción no se detectaron valores fuera de límites IQR (avg_weekly_usage_hours: 0, last_login_days_ago: 0, support_tickets: 0, payment_failures: 0).

Las correlaciones de Pearson fueron: en suscripción, uso semanal y churn -0,104, recencia y churn 0,186, tickets y churn 0,150, fallos de pago y churn 0,214, y uso semanal y recencia -0,002; en Telco, llamadas al servicio y churn 0,221, y minutos diurnos y churn 0,215. Son asociaciones descriptivas, no causalidad ni capacidad predictiva probada.

## 7. Respuesta a la pregunta analítica y hallazgos clave

**Respuesta principal:** Los datos muestran asociaciones entre cancelación y baja utilización, mayor inactividad, acumulación de tickets o llamadas de soporte y fallos de pago. Sin embargo, no pueden validar patrones específicos de los primeros 30 días ni afirmar qué variables permiten predecir el riesgo, porque no contienen una ventana temporal uniforme ni un modelo validado.

### Hallazgos

1. **Uso bajo:** 76,3 % de churn frente a 52,3 % en uso medio y 53,6 % en uso alto; la diferencia sugiere priorizar una revisión de clientes con baja actividad.
2. **Inactividad:** 66,0 % de churn con 30 a 60 días sin inicio de sesión frente a 41,9 % con 0 a 14 días; su implicación es reforzar campañas de reactivación.
3. **Tickets y fallos de pago:** 65,3 % de churn con 6 a 8 tickets frente a 49,3 % con 0 a 2; 66,1 % con 2 a 5 fallos de pago frente a 39,9 % con 0 a 1. Esto sugiere revisar la resolución de soporte y los procesos de cobro.
4. **Llamadas de servicio en Telco:** 50,7 % de churn con 4 o más llamadas frente a 10,9 % con 0 a 1 y 11,0 % con 2 a 3; esto sugiere escalar casos recurrentes a revisión.
5. **Uso diurno:** 48,9 % de churn en el grupo alto frente a 11,9 % en el bajo y 9,4 % en el medio; conviene investigar el patrón sin asumir que el uso diurno cause la cancelación.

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

Joshi, J. (2026, 27 de enero). *Customer Subscription Churn and Usage Patterns* [Conjunto de datos]. Kaggle. https://www.kaggle.com/datasets/jayjoshi37/customer-subscription-churn-and-usage-patterns

Matplotlib development team. (2026). *Matplotlib documentation*. https://matplotlib.org/stable/

mustafaoz158. (2025, 12 de marzo). *Telco Customer Churn Prediction* [Kaggle Notebook]. Kaggle. https://www.kaggle.com/code/mustafaoz158/telco-customer-churn-prediction

Pandas development team. (2026). *Pandas documentation*. https://pandas.pydata.org/docs/
