# Churn en plataformas digitales: análisis e informe EV09

Proyecto individual de ciencia de datos (SENA, Tecnólogo en Análisis y Desarrollo de Software, ficha 3223873) sobre el **análisis descriptivo de patrones asociados con la cancelación de suscripciones (churn)**.

**Aprendiz:** Nicolás Muñoz Hernández · CTMA – SENA, Regional Antioquia

## Pregunta analítica

¿Qué patrones de interacción, frecuencia de uso y soporte se asocian con el churn en los dos datasets disponibles?

> Los datasets no ofrecen una ventana temporal uniforme para los primeros 30 días. Por ello, el análisis describe las variables disponibles de uso, recencia, tickets, llamadas de soporte y fallos de pago, sin afirmar capacidad predictiva.

## Resultados principales de EV09

- **Suscripción:** el 76,3 % del grupo de bajo uso canceló, frente a 52,3 % en uso medio y 53,6 % en uso alto.
- **Recencia:** el 66,0 % de los clientes con 30 a 60 días desde el último inicio canceló, frente a 41,9 % con 0 a 14 días.
- **Tickets y pagos:** el 65,3 % con 6 a 8 tickets canceló; el 66,1 % con 2 a 5 fallos de pago canceló, frente a 39,9 % con 0 a 1 fallos.
- **Telco:** el 50,7 % con 4 o más llamadas al servicio canceló, frente a 10,9 % y 11,0 % en los grupos de 0 a 1 y 2 a 3 llamadas.
- Los resultados son asociaciones descriptivas: no establecen causalidad ni corresponden a un modelo predictivo validado. Los datos tampoco permiten medir una ventana uniforme de los primeros 30 días.

![Uso semanal](reports/figures/subscription_weekly_usage_histogram.png)

![Churn por llamadas de soporte](reports/figures/telco_service_calls_churn_bars.png)

## Fuentes de datos

| Dataset | Archivo | Filas | Columnas | Fuente |
|---|---|---|---|---|
| Suscripción (SaaS, sintético) | `data/raw/customer_subscription_churn_usage_patterns.csv` | 2.800 | 10 | [Kaggle: Customer Subscription Churn and Usage Patterns](https://www.kaggle.com/datasets/jayjoshi37/customer-subscription-churn-and-usage-patterns) |
| Telco (telecomunicaciones) | `data/raw/churn.csv` | 4.250 | 21 | [Kaggle Notebook: Telco Customer Churn Prediction](https://www.kaggle.com/code/mustafaoz158/telco-customer-churn-prediction) |

Los archivos originales se conservan **sin modificar** en `data/raw/`.

## Estructura del proyecto

```
proyecto-churn/
├── README.md
├── prompts.md                # bitácora de prompts EV09
├── .gitignore
├── requirements.txt
├── data/
│   ├── raw/                  # datasets originales
│   └── processed/            # datasets limpios y estructurados (generados)
├── notebooks/
│   ├── data_quality.ipynb        # diagnóstico de calidad (actividad anterior)
│   ├── data_preparation.ipynb    # limpieza, análisis y estructuración
│   └── analytical_report.ipynb   # análisis EV09 y visualizaciones
├── docs/
│   └── sustentacion_EV09.md      # guion de preparación
├── scripts/
│   ├── generate_ev09_outputs.py  # genera cuaderno, diccionario e informe
│   └── generate_presentation.py  # genera las diapositivas
└── reports/
    ├── data_quality.md           # informe del diagnóstico (actividad anterior)
    ├── data_dictionary.md        # diccionario completo de datos EV09
    ├── analytical_report.md      # informe analítico EV09
    ├── analytical_report.pdf     # versión PDF del informe
    ├── EV09_sustentacion.pptx    # presentación de sustentación
    └── figures/                  # figuras exportadas
```

## Cómo ejecutarlo (Windows)

```
git clone https://github.com/nicolasmunosh/proyecto-churn.git
cd proyecto-churn
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

Después abre `notebooks/analytical_report.ipynb` en VS Code, elige el kernel `.venv` y ejecuta **Run All**. El cuaderno carga los Parquet procesados, calcula resultados y exporta ocho visualizaciones a `reports/figures/`. Para regenerar el cuaderno, diccionario, informe Markdown y PDF con figuras incrustadas, ejecuta `python scripts/generate_ev09_outputs.py`. Para regenerar las diapositivas, ejecuta `python scripts/generate_presentation.py`.

El informe detallado está en [reports/analytical_report.md](reports/analytical_report.md), su PDF en [reports/analytical_report.pdf](reports/analytical_report.pdf), el diccionario en [reports/data_dictionary.md](reports/data_dictionary.md), la presentación en [reports/EV09_sustentacion.pptx](reports/EV09_sustentacion.pptx) y la bitácora de prompts en [prompts.md](prompts.md).

## Transformaciones realizadas

**Limpieza y estandarización (Lección 2)**

| Tema | Resultado | Decisión |
|---|---|---|
| Duplicados | 0 exactos, 0 por identificador, 0 ignorando el identificador | No se elimina nada; la función queda en el pipeline |
| Nulos | 0 (ni vacíos ni `NA`) | No se imputa |
| Ceros sospechosos | 2 clientes de Telco con 0 minutos diurnos | Se conservan y se marcan con `zero_day_usage` |
| Tipos | `signup_date` texto, `churn` en dos formatos | `signup_date` a fecha; `churn` a 0/1 en ambos; `plan_type` categoría ordenada; enteros reducidos |
| Texto | `area_code` como `area_code_510`, textos sin normalizar | Se deja el número; `state` en mayúsculas |

Se usan funciones reutilizables encadenadas con `pipe()`, un registro de cambios por paso y validaciones con `assert`.

**Análisis (Lección 3)**

Filtros (booleanos, `isin`, `between`, `query`), ordenamiento, `groupby`/`agg`, tablas dinámicas y seis indicadores de tasa de churn:

| Indicador | Dataset | Variable |
|---|---|---|
| IND-1 | Suscripción | Uso semanal |
| IND-2 | Suscripción | Días sin iniciar sesión |
| IND-3 | Suscripción | Tickets de soporte |
| IND-4 | Suscripción | Fallos de pago |
| IND-5 | Telco | Llamadas a servicio al cliente |
| IND-6 | Telco | Uso diurno |

**Estructuración (Lección 4)**

- Los dos datasets **no se combinan**: no comparten una clave (`user_id` es un entero y `customer_id` un UUID), no se solapan y son negocios distintos. Unirlos sería una combinación artificial.
- Cada dataset se estructura por separado: variables derivadas (`total_minutes`, `total_calls`, `total_charge`), categorías, banderas de riesgo y eliminación de columnas redundantes (`monthly_fee`, que depende del plan, y los cargos por franja, que son una tarifa fija por minuto).
- Validaciones de claves, cantidades y coherencia de las variables derivadas con los datos originales.

## Archivos generados en `data/processed/`

| Archivo | Contenido |
|---|---|
| `subscription_features.parquet` / `.csv` | Dataset de suscripción estructurado (2.800 filas, 19 columnas) |
| `telco_features.parquet` / `.csv` | Dataset Telco estructurado (4.250 filas, 28 columnas) |
| `churn_indicators.csv` | Tabla con los indicadores de churn por grupo |

Parquet conserva los tipos (fechas, categorías); el CSV sirve para consulta rápida.

## Limitaciones

- No existe una ventana temporal uniforme para analizar los primeros 30 días.
- El dataset de suscripción es sintético, y en él `tenure_months` no es coherente con `signup_date`.
- Los indicadores muestran asociación, no causalidad, y los umbrales de riesgo se eligieron observando los mismos datos.

## Historial de versiones

El proyecto sigue el flujo `main` ← `develop` ← ramas `feature/...`. Esta etapa se desarrolló en `feature/project-data-preparation`. El diagnóstico de calidad de la actividad anterior se conserva en `notebooks/data_quality.ipynb` y `reports/data_quality.md`.
