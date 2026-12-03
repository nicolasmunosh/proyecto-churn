# Diccionario de datos procesados

Los tipos Pandas se obtuvieron directamente de los Parquet. Las unidades no especificadas por la fuente se indican expresamente.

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
