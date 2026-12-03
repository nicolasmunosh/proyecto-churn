# Diccionario resumido de datos

## Suscripción SaaS

| Variable | Descripción | Tipo Pandas | Tipo estadístico | Unidad |
|---|---|---|---|---|
| `user_id` | Identificador del cliente | int16 | Nominal | Identificador |
| `signup_date` | Fecha de registro | datetime64[us] | Temporal | Fecha |
| `plan_type` | Tipo de plan | category | Nominal | Categoría |
| `avg_weekly_usage_hours` | Promedio semanal de uso | float64 | Continua | Horas |
| `support_tickets` | Tickets acumulados de soporte | int8 | Discreta | Tickets |
| `payment_failures` | Fallos acumulados de pago | int8 | Discreta | Fallos |
| `tenure_months` | Antigüedad reportada | int8 | Discreta | Meses |
| `last_login_days_ago` | Días desde el último inicio | int8 | Discreta | Días |
| `churn` | Cancelación normalizada | int8 | Nominal binaria | 0/1 |

## Telco

| Variable | Descripción | Tipo Pandas | Tipo estadístico | Unidad |
|---|---|---|---|---|
| `customer_id` | Identificador del cliente | str | Nominal | Identificador |
| `state` | Estado o provincia | category | Nominal | Categoría |
| `account_length` | Antigüedad de la cuenta | int16 | Discreta | Días o período |
| `number_customer_service_calls` | Llamadas a servicio al cliente | int8 | Discreta | Llamadas |
| `total_day_minutes` | Minutos diurnos | float64 | Continua | Minutos |
| `total_day_calls` | Llamadas diurnas | int16 | Discreta | Llamadas |
| `churn` | Cancelación normalizada | int8 | Nominal binaria | 0/1 |

Se verificó la carga de 2.800 filas en el dataset de suscripción y 4.250 filas en Telco.
