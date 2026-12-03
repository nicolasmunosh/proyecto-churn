from pathlib import Path
import json
import re

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import Image as ReportImage
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT / "reports" / "figures"
FIGURES.mkdir(parents=True, exist_ok=True)

subscription = pd.read_parquet(ROOT / "data" / "processed" / "subscription_features.parquet")
telco = pd.read_parquet(ROOT / "data" / "processed" / "telco_features.parquet")

subscription_stats = subscription[
    ["avg_weekly_usage_hours", "last_login_days_ago", "support_tickets", "payment_failures"]
].describe()


def save_bar(table, column, title, xlabel, ylabel, filename, color="#4472C4"):
    order = list(table.index)
    values = table[column]
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(order, values, color=color)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_ylim(0, max(80, values.max() * 1.12))
    ax.bar_label(bars, labels=[f"{v:.1f}%".replace(".", ",") for v in values], padding=3)
    plt.xticks(rotation=20, ha="right")
    fig.tight_layout()
    fig.savefig(FIGURES / filename, dpi=180, bbox_inches="tight")
    plt.close(fig)


usage = (
    subscription.groupby("usage_group", observed=True)["churn"]
    .agg(clientes="size", cancelaciones="sum", tasa="mean")
    .reset_index()
)
recency = (
    subscription.groupby("recency_group", observed=True)["churn"]
    .agg(clientes="size", cancelaciones="sum", tasa="mean")
    .reset_index()
)
tickets = (
    subscription.groupby("tickets_group", observed=True)["churn"]
    .agg(clientes="size", cancelaciones="sum", tasa="mean")
    .reset_index()
)
payments = (
    subscription.groupby("payment_group", observed=True)["churn"]
    .agg(clientes="size", cancelaciones="sum", tasa="mean")
    .reset_index()
)
service_calls = (
    telco.groupby("service_calls_group", observed=True)["churn"]
    .agg(clientes="size", cancelaciones="sum", tasa="mean")
    .reset_index()
)
day_usage = (
    telco.groupby("day_usage_group", observed=True)["churn"]
    .agg(clientes="size", cancelaciones="sum", tasa="mean")
    .reset_index()
)

# Figure 1: histogram
fig, ax = plt.subplots(figsize=(9, 5))
ax.hist(subscription["avg_weekly_usage_hours"], bins=20, color="#4472C4", edgecolor="white")
ax.axvline(subscription["avg_weekly_usage_hours"].mean(), color="#C00000", linestyle="--", label=f"Media: {subscription['avg_weekly_usage_hours'].mean():.1f} h".replace(".", ","))
ax.axvline(subscription["avg_weekly_usage_hours"].median(), color="#70AD47", linestyle="-.", label=f"Mediana: {subscription['avg_weekly_usage_hours'].median():.1f} h".replace(".", ","))
ax.set_title("Distribución del uso semanal en suscripciones")
ax.set_xlabel("Uso semanal (horas)")
ax.set_ylabel("Número de clientes")
ax.legend()
fig.tight_layout()
fig.savefig(FIGURES / "subscription_weekly_usage_histogram.png", dpi=180, bbox_inches="tight")
plt.close(fig)

# Figure 2: grouped bars
usage["tasa_pct"] = usage["tasa"] * 100
save_bar(usage.set_index("usage_group"), "tasa_pct", "Tasa de churn según uso semanal", "Grupo de uso semanal", "Churn (%)", "subscription_usage_churn_bars.png")

# Figure 3: grouped bars
recency["tasa_pct"] = recency["tasa"] * 100
save_bar(recency.set_index("recency_group"), "tasa_pct", "Tasa de churn según recencia de actividad", "Días desde el último inicio de sesión", "Churn (%)", "subscription_recency_churn_bars.png", "#ED7D31")

# Figure 4: grouped bars
tickets["tasa_pct"] = tickets["tasa"] * 100
save_bar(tickets.set_index("tickets_group"), "tasa_pct", "Tasa de churn según tickets de soporte", "Grupo de tickets", "Churn (%)", "subscription_support_tickets_bars.png", "#5B9BD5")

# Figure 5: boxplot
fig, ax = plt.subplots(figsize=(9, 5))
telco.boxplot(column="total_day_minutes", by="churn", ax=ax, grid=False)
ax.set_title("Minutos diurnos según estado de churn")
fig.suptitle("")
ax.set_xlabel("Churn (0 = permanece, 1 = cancela)")
ax.set_ylabel("Minutos diurnos")
fig.tight_layout()
fig.savefig(FIGURES / "telco_day_minutes_boxplot.png", dpi=180, bbox_inches="tight")
plt.close(fig)

# Figure 6: bar chart
service_calls["tasa_pct"] = service_calls["tasa"] * 100
save_bar(service_calls.set_index("service_calls_group"), "tasa_pct", "Tasa de churn según llamadas al servicio al cliente", "Grupo de llamadas", "Churn (%)", "telco_service_calls_churn_bars.png", "#A5A5A5")

day_usage["tasa_pct"] = day_usage["tasa"] * 100
save_bar(day_usage.set_index("day_usage_group"), "tasa_pct", "Tasa de churn según uso diurno", "Grupo de uso diurno", "Churn (%)", "telco_day_usage_churn_bars.png", "#70AD47")

fig, ax = plt.subplots(figsize=(9, 5))
scatter = ax.scatter(
    subscription["avg_weekly_usage_hours"],
    subscription["last_login_days_ago"],
    c=subscription["churn"],
    cmap="coolwarm",
    alpha=0.55,
)
ax.set_title("Uso semanal y recencia de actividad en suscripciones")
ax.set_xlabel("Uso semanal (horas)")
ax.set_ylabel("Días desde el último inicio de sesión")
legend = fig.colorbar(scatter, ax=ax)
legend.set_label("Churn (0 = permanece, 1 = cancela)")
fig.tight_layout()
fig.savefig(FIGURES / "subscription_usage_vs_recency_scatter.png", dpi=180, bbox_inches="tight")
plt.close(fig)

correlations = {
    "subscription_usage_churn": subscription[["avg_weekly_usage_hours", "churn"]].corr().iloc[0, 1],
    "subscription_recency_churn": subscription[["last_login_days_ago", "churn"]].corr().iloc[0, 1],
    "subscription_tickets_churn": subscription[["support_tickets", "churn"]].corr().iloc[0, 1],
    "subscription_payment_churn": subscription[["payment_failures", "churn"]].corr().iloc[0, 1],
    "subscription_usage_recency": subscription[["avg_weekly_usage_hours", "last_login_days_ago"]].corr().iloc[0, 1],
    "telco_service_calls_churn": telco[["number_customer_service_calls", "churn"]].corr().iloc[0, 1],
    "telco_day_minutes_churn": telco[["total_day_minutes", "churn"]].corr().iloc[0, 1],
}


def format_corr(value):
    return f"{value:.3f}".replace(".", ",")


def iqr_outlier_count(series):
    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    return int(((series < lower) | (series > upper)).sum()), lower, upper


telco_minute_outliers = iqr_outlier_count(telco["total_day_minutes"])[0]
telco_call_outliers = iqr_outlier_count(telco["number_customer_service_calls"])[0]
subscription_iqr_outliers = {
    column: iqr_outlier_count(subscription[column])[0]
    for column in ["avg_weekly_usage_hours", "last_login_days_ago", "support_tickets", "payment_failures"]
}
subscription_outlier_summary = ", ".join(
    "{}: {}".format(column, count) for column, count in subscription_iqr_outliers.items()
)

descriptions = {
    "user_id": ("Identificador del usuario", "Nominal", "Identificador"),
    "signup_date": ("Fecha de registro", "Temporal", "Fecha"),
    "plan_type": ("Plan contratado", "Ordinal", "Categoría"),
    "avg_weekly_usage_hours": ("Promedio de uso semanal", "Continua", "Horas por semana"),
    "support_tickets": ("Cantidad acumulada de tickets de soporte", "Discreta", "Tickets"),
    "payment_failures": ("Cantidad de fallos de pago", "Discreta", "Fallos"),
    "tenure_months": ("Antigüedad reportada de la suscripción", "Discreta", "Meses"),
    "last_login_days_ago": ("Días desde el último inicio de sesión", "Discreta", "Días"),
    "churn": ("Indicador de cancelación", "Nominal binaria", "0 = no, 1 = sí"),
    "usage_group": ("Grupo ordinal de uso semanal", "Ordinal", "Categoría"),
    "tickets_group": ("Grupo ordinal de cantidad de tickets", "Ordinal", "Categoría"),
    "payment_group": ("Grupo ordinal de fallos de pago", "Ordinal", "Categoría"),
    "recency_group": ("Grupo ordinal de días desde el último inicio", "Ordinal", "Categoría"),
    "flag_low_usage": ("Indicador de uso bajo", "Nominal binaria", "0/1"),
    "flag_many_tickets": ("Indicador de muchos tickets", "Nominal binaria", "0/1"),
    "flag_payment_failures": ("Indicador de fallos de pago", "Nominal binaria", "0/1"),
    "flag_inactive": ("Indicador de inactividad", "Nominal binaria", "0/1"),
    "risk_flags": ("Cantidad de indicadores de riesgo activados", "Discreta", "Indicadores"),
    "risk_level": ("Nivel ordinal de riesgo construido", "Ordinal", "Categoría"),
    "customer_id": ("Identificador del cliente", "Nominal", "Identificador"),
    "state": ("Estado asociado al cliente", "Nominal", "Código de estado"),
    "account_length": ("Antigüedad reportada de la cuenta", "Discreta", "Unidad original no documentada"),
    "area_code": ("Código de área telefónica", "Nominal", "Código"),
    "international_plan": ("Indicador de plan internacional", "Nominal binaria", "0/1"),
    "voice_mail_plan": ("Indicador de plan de buzón de voz", "Nominal binaria", "0/1"),
    "number_vmail_messages": ("Cantidad de mensajes de voz", "Discreta", "Mensajes"),
    "total_day_minutes": ("Minutos de uso diurno", "Continua", "Minutos"),
    "total_day_calls": ("Llamadas diurnas", "Discreta", "Llamadas"),
    "total_eve_minutes": ("Minutos de uso vespertino", "Continua", "Minutos"),
    "total_eve_calls": ("Llamadas vespertinas", "Discreta", "Llamadas"),
    "total_night_minutes": ("Minutos de uso nocturno", "Continua", "Minutos"),
    "total_night_calls": ("Llamadas nocturnas", "Discreta", "Llamadas"),
    "total_intl_minutes": ("Minutos de uso internacional", "Continua", "Minutos"),
    "total_intl_calls": ("Llamadas internacionales", "Discreta", "Llamadas"),
    "number_customer_service_calls": ("Llamadas al servicio al cliente", "Discreta", "Llamadas"),
    "service_calls_group": ("Grupo ordinal de llamadas al servicio", "Ordinal", "Categoría"),
    "day_usage_group": ("Grupo ordinal de minutos diurnos", "Ordinal", "Categoría"),
    "flag_intl_plan": ("Indicador de plan internacional", "Nominal binaria", "0/1"),
    "flag_many_calls": ("Indicador de muchas llamadas al servicio", "Nominal binaria", "0/1"),
    "flag_high_day_usage": ("Indicador de uso diurno alto", "Nominal binaria", "0/1"),
    "total_minutes": ("Suma de minutos de todas las franjas", "Continua", "Minutos"),
    "total_calls": ("Suma de llamadas de todas las franjas", "Discreta", "Llamadas"),
    "total_charge": ("Cargo total derivado", "Continua", "Unidad monetaria no documentada"),
    "zero_day_usage": ("Indicador de cero minutos diurnos", "Nominal binaria", "0/1"),
}


def make_dictionary(dataframe, dataset_name):
    rows = [
        "| Variable | Descripción | Tipo Pandas | Tipo estadístico | Unidad |",
        "|---|---|---|---|---|",
    ]
    for column, dtype in dataframe.dtypes.items():
        description, statistical_type, unit = descriptions[column]
        rows.append(
            f"| `{column}` | {description} | `{dtype}` | {statistical_type} | {unit} |"
        )
    return f"### {dataset_name}\n\n" + "\n".join(rows)


subscription_dictionary = make_dictionary(subscription, "Suscripción SaaS")
telco_dictionary = make_dictionary(telco, "Telco")
dictionary_markdown = (
    "### 4.3 Diccionario de datos\n\n"
    + subscription_dictionary
    + "\n\n"
    + telco_dictionary
)
(ROOT / "reports" / "data_dictionary.md").write_text(
    "# Diccionario de datos procesados\n\n"
    "Los tipos Pandas se obtuvieron directamente de los Parquet. "
    "Las unidades no especificadas por la fuente se indican expresamente.\n\n"
    + subscription_dictionary
    + "\n\n"
    + telco_dictionary
    + "\n",
    encoding="utf-8",
)

markdown = f"""# Informe analítico: churn en plataformas digitales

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

{dictionary_markdown}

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

**Figura 5.** El diagrama de dispersión compara uso semanal y días desde el último inicio de sesión. La correlación entre ambas variables fue {format_corr(correlations['subscription_usage_recency'])}, prácticamente nula en estos datos.

### 6.6 Telco

![Churn por llamadas](figures/telco_service_calls_churn_bars.png)

**Figura 6.** El grupo con 4 o más llamadas al servicio al cliente registró 50,7 % de churn frente a 10,9 % y 11,0 % en los grupos con menos llamadas.

![Churn por uso diurno](figures/telco_day_usage_churn_bars.png)

**Figura 7.** El grupo de uso diurno alto registró 48,9 % de churn, frente a 11,9 % en uso bajo y 9,4 % en uso medio.

![Minutos diurnos](figures/telco_day_minutes_boxplot.png)

**Figura 8.** La distribución de minutos diurnos difiere según el estado de churn. La correlación descriptiva entre minutos diurnos y churn fue {format_corr(correlations['telco_day_minutes_churn'])}.

El rango intercuartílico identificó {telco_minute_outliers} posibles valores atípicos en `total_day_minutes` y {telco_call_outliers} observaciones por encima del límite superior en llamadas a servicio. No se eliminaron: las llamadas altas corresponden al grupo de 4 o más llamadas y son potencialmente informativas para churn. En las cuatro variables cuantitativas principales de suscripción no se detectaron valores fuera de límites IQR ({subscription_outlier_summary}).

Las correlaciones de Pearson fueron: en suscripción, uso semanal y churn {format_corr(correlations['subscription_usage_churn'])}, recencia y churn {format_corr(correlations['subscription_recency_churn'])}, tickets y churn {format_corr(correlations['subscription_tickets_churn'])}, fallos de pago y churn {format_corr(correlations['subscription_payment_churn'])}, y uso semanal y recencia {format_corr(correlations['subscription_usage_recency'])}; en Telco, llamadas al servicio y churn {format_corr(correlations['telco_service_calls_churn'])}, y minutos diurnos y churn {format_corr(correlations['telco_day_minutes_churn'])}. Son asociaciones descriptivas, no causalidad ni capacidad predictiva probada.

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
"""

(ROOT / "reports" / "analytical_report.md").write_text(markdown, encoding="utf-8")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleCenter", parent=styles["Title"], alignment=TA_CENTER))
styles.add(ParagraphStyle(name="ReportBody", parent=styles["BodyText"], fontSize=8.5, leading=11))
styles.add(ParagraphStyle(name="TableBody", parent=styles["BodyText"], fontSize=6.5, leading=8))
doc = SimpleDocTemplate(
    str(ROOT / "reports" / "analytical_report.pdf"),
    pagesize=letter,
    rightMargin=1.8 * cm,
    leftMargin=1.8 * cm,
    topMargin=1.8 * cm,
    bottomMargin=1.8 * cm,
)
story = []


def inline_markup(text):
    text = (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", text)
    return re.sub(r"`([^`]+)`", r'<font name="Courier">\1</font>', text)


def add_markdown_table(lines):
    rows = []
    for line in lines:
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
            continue
        rows.append([Paragraph(inline_markup(cell), styles["TableBody"]) for cell in cells])
    if not rows:
        return
    table = Table(rows, repeatRows=1, hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#D9EAF7")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#1F4E79")),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#9EADBA")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 4),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ("TOPPADDING", (0, 0), (-1, -1), 3),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ]
        )
    )
    story.append(table)
    story.append(Spacer(1, 6))


for block in markdown.split("\n\n"):
    text = block.strip()
    if not text:
        continue
    lines = text.splitlines()
    if len(lines) == 1 and text.startswith("# "):
        story.append(Paragraph(inline_markup(text[2:]), styles["TitleCenter"]))
    elif len(lines) == 1 and text.startswith("## "):
        story.append(Spacer(1, 10))
        story.append(Paragraph(inline_markup(text[3:]), styles["Heading1"]))
    elif len(lines) == 1 and text.startswith("### "):
        story.append(Spacer(1, 6))
        story.append(Paragraph(inline_markup(text[4:]), styles["Heading2"]))
    elif all(line.strip().startswith("|") for line in lines):
        add_markdown_table(lines)
    elif len(lines) == 1 and text.startswith("!["):
        match = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", text)
        if match:
            image_path = ROOT / "reports" / match.group(2)
            image = ReportImage(str(image_path))
            scale = min((16.5 * cm) / image.drawWidth, (9.5 * cm) / image.drawHeight)
            image.drawWidth *= scale
            image.drawHeight *= scale
            story.append(image)
            story.append(Spacer(1, 6))
    else:
        rendered_lines = []
        for line in lines:
            if line.startswith("- "):
                rendered_lines.append("&#8226; " + inline_markup(line[2:]))
            else:
                rendered_lines.append(inline_markup(line))
        story.append(Paragraph("<br/>".join(rendered_lines), styles["ReportBody"]))
        story.append(Spacer(1, 4))


def draw_page_number(canvas, document):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.drawRightString(letter[0] - 1.8 * cm, 1.0 * cm, str(document.page))
    canvas.restoreState()


doc.build(story, onFirstPage=draw_page_number, onLaterPages=draw_page_number)

def md_cell(text):
    import uuid

    return {"cell_type": "markdown", "id": str(uuid.uuid4())[:8], "metadata": {}, "source": text.splitlines(True)}


def code_cell(text):
    import uuid

    return {
        "cell_type": "code",
        "id": str(uuid.uuid4())[:8],
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": text.splitlines(True),
    }


cells = [
    md_cell(
        "# Informe analítico de churn en plataformas digitales\n\n"
        "**Evidencia:** GA1-220501094-01-AA1-EV09  \n"
        "**Aprendiz:** Nicolás Muñoz Hernández · **Ficha:** 3223873"
    ),
    md_cell(
        "## Momento 2. Retomar el proyecto y verificar el dataset\n\n"
        "**Pregunta:** ¿Qué patrones de interacción, frecuencia de uso y soporte se asocian "
        "con el churn? Ningún dataset contiene una ventana uniforme de 30 días; el análisis "
        "usa las variables acumuladas disponibles.\n\n"
        "Subpreguntas: (1) ¿Cómo varía el churn según uso semanal y recencia? "
        "(2) ¿Cómo varía según tickets y fallos de pago? "
        "(3) ¿Cómo varía según llamadas de servicio y uso diurno? "
        "(4) ¿Qué asociaciones se observan por separado en las dos poblaciones?\n\n"
        "El diccionario completo está en `reports/data_dictionary.md`."
    ),
    md_cell("## Momento 3. Carga y validación de los datos"),
    code_cell(
        "from pathlib import Path\n"
        "import pandas as pd\n"
        "import matplotlib.pyplot as plt\n\n"
        "ROOT = next((p for p in [Path('..'), Path('.')] "
        "if (p / 'data' / 'processed').exists()), None)\n"
        "assert ROOT is not None, 'No se encontró data/processed desde la ubicación del notebook.'\n"
        "subscription = pd.read_parquet(ROOT / 'data' / 'processed' / 'subscription_features.parquet')\n"
        "telco = pd.read_parquet(ROOT / 'data' / 'processed' / 'telco_features.parquet')\n"
        "print('Suscripción:', subscription.shape)\n"
        "print('Telco:', telco.shape)\n"
        "assert subscription.shape == (2800, 19)\n"
        "assert telco.shape == (4250, 28)\n"
        "display(subscription.dtypes.to_frame('dtype'))\n"
        "display(telco.dtypes.to_frame('dtype'))\n"
        "print('Información de suscripción:')\n"
        "subscription.info()\n"
        "print('Información de Telco:')\n"
        "telco.info()"
    ),
    code_cell(
        "print('Nulos suscripción:', int(subscription.isna().sum().sum()))\n"
        "print('Duplicados suscripción:', int(subscription.duplicated().sum()))\n"
        "print('Nulos Telco:', int(telco.isna().sum().sum()))\n"
        "print('Duplicados Telco:', int(telco.duplicated().sum()))\n"
        "assert subscription.isna().sum().sum() == 0\n"
        "assert telco.isna().sum().sum() == 0"
    ),
    md_cell("## Momento 4. Análisis univariado"),
    code_cell(
        "subscription_quantitative = [\n"
        "    'avg_weekly_usage_hours', 'last_login_days_ago',\n"
        "    'support_tickets', 'payment_failures'\n"
        "]\n"
        "telco_quantitative = [\n"
        "    'account_length', 'number_customer_service_calls',\n"
        "    'total_day_minutes', 'total_minutes', 'total_calls', 'total_charge'\n"
        "]\n"
        "display(subscription[subscription_quantitative].describe().T)\n"
        "display(telco[telco_quantitative].describe().T)"
    ),
    code_cell(
        "for dataset_name, frame, columns in [\n"
        "    ('Suscripción', subscription, ['plan_type', 'churn']),\n"
        "    ('Telco', telco, ['state', 'international_plan', 'voice_mail_plan', 'churn'])\n"
        "]:\n"
        "    print(f'\\n{dataset_name}')\n"
        "    for column in columns:\n"
        "        print(f'\\n{column}: frecuencias absolutas')\n"
        "        display(frame[column].value_counts(dropna=False).to_frame('clientes'))\n"
        "        print(f'{column}: frecuencias relativas (%)')\n"
        "        display((frame[column].value_counts(normalize=True, dropna=False) * 100).round(2).to_frame('porcentaje'))"
    ),
    md_cell(
        "**Interpretación univariada:** en suscripción, el uso semanal promedio es 12,89 horas "
        "(mediana 12,80); el promedio de días desde el último inicio es 30. El churn es 57,32 % "
        "(1.605 de 2.800). En Telco, churn es 14,07 % (598 de 4.250)."
    ),
    code_cell(
        "FIGURES = ROOT / 'reports' / 'figures'\n"
        "FIGURES.mkdir(parents=True, exist_ok=True)\n"
        "fig, ax = plt.subplots(figsize=(9, 5))\n"
        "ax.hist(subscription['avg_weekly_usage_hours'], bins=20, color='#4472C4', edgecolor='white')\n"
        "ax.axvline(subscription['avg_weekly_usage_hours'].mean(), color='#C00000', linestyle='--', label=f\"Media: {subscription['avg_weekly_usage_hours'].mean():.1f} h\".replace('.', ','))\n"
        "ax.axvline(subscription['avg_weekly_usage_hours'].median(), color='#70AD47', linestyle='-.', label=f\"Mediana: {subscription['avg_weekly_usage_hours'].median():.1f} h\".replace('.', ','))\n"
        "ax.set(title='Distribución del uso semanal en suscripciones', xlabel='Uso semanal (horas)', ylabel='Número de clientes')\n"
        "ax.legend()\n"
        "fig.tight_layout()\n"
        "fig.savefig(FIGURES / 'subscription_weekly_usage_histogram.png', dpi=180, bbox_inches='tight')\n"
        "plt.show()\n"
        "plt.close(fig)"
    ),
    md_cell("## Momento 5. Análisis bivariado, segmentos y visualizaciones"),
    code_cell(
        "def churn_by_group(frame, group_column):\n"
        "    return (frame.groupby(group_column, observed=True)['churn']\n"
        "            .agg(clientes='size', cancelaciones='sum', tasa_churn='mean')\n"
        "            .assign(tasa_churn_pct=lambda result: result['tasa_churn'].mul(100).round(1)))\n\n"
        "usage_rates = churn_by_group(subscription, 'usage_group')\n"
        "recency_rates = churn_by_group(subscription, 'recency_group')\n"
        "tickets_rates = churn_by_group(subscription, 'tickets_group')\n"
        "payments_rates = churn_by_group(subscription, 'payment_group')\n"
        "service_rates = churn_by_group(telco, 'service_calls_group')\n"
        "day_usage_rates = churn_by_group(telco, 'day_usage_group')\n"
        "for label, result in [('Uso', usage_rates), ('Recencia', recency_rates),\n"
        "                      ('Tickets', tickets_rates), ('Fallos de pago', payments_rates),\n"
        "                      ('Llamadas Telco', service_rates), ('Uso diurno Telco', day_usage_rates)]:\n"
        "    print(label)\n"
        "    display(result)"
    ),
    md_cell(
        "**Interpretación por segmentos:** el grupo de uso bajo tiene 76,3 % de churn; "
        "la recencia de 30–60 días, 66,0 %; 6–8 tickets, 65,3 %; y 2–5 fallos de pago, 66,1 %. "
        "En Telco, 4 o más llamadas de servicio tienen 50,7 % de churn. Son asociaciones."
    ),
    code_cell(
        "def plot_churn_rate(rate_table, title, xlabel, filename, color):\n"
        "    fig, ax = plt.subplots(figsize=(9, 5))\n"
        "    values = rate_table['tasa_churn_pct']\n"
        "    bars = ax.bar(rate_table.index.astype(str), values, color=color)\n"
        "    ax.bar_label(bars, labels=[f'{value:.1f}%'.replace('.', ',') for value in values], padding=3)\n"
        "    ax.set(title=title, xlabel=xlabel, ylabel='Churn (%)', ylim=(0, 80))\n"
        "    plt.xticks(rotation=20, ha='right')\n"
        "    fig.tight_layout()\n"
        "    fig.savefig(FIGURES / filename, dpi=180, bbox_inches='tight')\n"
        "    plt.show()\n"
        "    plt.close(fig)\n\n"
        "plot_churn_rate(usage_rates, 'Tasa de churn según uso semanal', 'Grupo de uso semanal', 'subscription_usage_churn_bars.png', '#4472C4')\n"
        "plot_churn_rate(recency_rates, 'Tasa de churn según recencia', 'Días desde el último inicio', 'subscription_recency_churn_bars.png', '#ED7D31')\n"
        "plot_churn_rate(tickets_rates, 'Tasa de churn según tickets de soporte', 'Grupo de tickets', 'subscription_support_tickets_bars.png', '#5B9BD5')\n"
        "plot_churn_rate(service_rates, 'Tasa de churn según llamadas al servicio', 'Grupo de llamadas', 'telco_service_calls_churn_bars.png', '#A5A5A5')\n"
        "plot_churn_rate(day_usage_rates, 'Tasa de churn según uso diurno', 'Grupo de uso diurno', 'telco_day_usage_churn_bars.png', '#70AD47')"
    ),
    md_cell(
        "**Interpretación de las gráficas por grupo:** el churn más alto en suscripción aparece "
        "en uso bajo; la tasa aumenta entre los grupos de recencia y tickets. En Telco, se observa "
        "una diferencia grande para 4 o más llamadas y para uso diurno alto. Las diferencias son "
        "descriptivas y no prueban causalidad."
    ),
    code_cell(
        "correlation_table = pd.DataFrame([\n"
        "    ['Suscripción', 'avg_weekly_usage_hours', 'churn', subscription[['avg_weekly_usage_hours', 'churn']].corr().iloc[0, 1]],\n"
        "    ['Suscripción', 'last_login_days_ago', 'churn', subscription[['last_login_days_ago', 'churn']].corr().iloc[0, 1]],\n"
        "    ['Suscripción', 'support_tickets', 'churn', subscription[['support_tickets', 'churn']].corr().iloc[0, 1]],\n"
        "    ['Suscripción', 'payment_failures', 'churn', subscription[['payment_failures', 'churn']].corr().iloc[0, 1]],\n"
        "    ['Suscripción', 'avg_weekly_usage_hours', 'last_login_days_ago', subscription[['avg_weekly_usage_hours', 'last_login_days_ago']].corr().iloc[0, 1]],\n"
        "    ['Telco', 'number_customer_service_calls', 'churn', telco[['number_customer_service_calls', 'churn']].corr().iloc[0, 1]],\n"
        "    ['Telco', 'total_day_minutes', 'churn', telco[['total_day_minutes', 'churn']].corr().iloc[0, 1]],\n"
        "], columns=['dataset', 'variable_1', 'variable_2', 'pearson_r'])\n"
        "display(correlation_table.round({'pearson_r': 3}))\n\n"
        "fig, ax = plt.subplots(figsize=(9, 5))\n"
        "scatter = ax.scatter(subscription['avg_weekly_usage_hours'], subscription['last_login_days_ago'], "
        "c=subscription['churn'], cmap='coolwarm', alpha=0.55)\n"
        "ax.set(title='Uso semanal y recencia de actividad en suscripciones', "
        "xlabel='Uso semanal (horas)', ylabel='Días desde el último inicio de sesión')\n"
        "colorbar = fig.colorbar(scatter, ax=ax)\n"
        "colorbar.set_label('Churn (0 = permanece, 1 = cancela)')\n"
        "fig.tight_layout()\n"
        "fig.savefig(FIGURES / 'subscription_usage_vs_recency_scatter.png', dpi=180, bbox_inches='tight')\n"
        "plt.show()\n"
        "plt.close(fig)\n"
        "print('Correlación uso semanal-recencia:', "
        "subscription[['avg_weekly_usage_hours', 'last_login_days_ago']].corr().iloc[0, 1])"
    ),
    code_cell(
        "fig, ax = plt.subplots(figsize=(9, 5))\n"
        "telco.boxplot(column='total_day_minutes', by='churn', ax=ax, grid=False)\n"
        "fig.suptitle('')\n"
        "ax.set(title='Minutos diurnos según estado de churn', xlabel='Churn (0 = permanece, 1 = cancela)', ylabel='Minutos diurnos')\n"
        "fig.tight_layout()\n"
        "fig.savefig(FIGURES / 'telco_day_minutes_boxplot.png', dpi=180, bbox_inches='tight')\n"
        "plt.show()\n"
        "plt.close(fig)"
    ),
    code_cell(
        "outlier_columns = {\n"
        "    'avg_weekly_usage_hours': subscription,\n"
        "    'last_login_days_ago': subscription,\n"
        "    'support_tickets': subscription,\n"
        "    'payment_failures': subscription,\n"
        "    'total_day_minutes': telco,\n"
        "    'number_customer_service_calls': telco,\n"
        "}\n"
        "outlier_rows = []\n"
        "for column, frame in outlier_columns.items():\n"
        "    q1 = frame[column].quantile(0.25)\n"
        "    q3 = frame[column].quantile(0.75)\n"
        "    iqr = q3 - q1\n"
        "    lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr\n"
        "    count = int(((frame[column] < lower) | (frame[column] > upper)).sum())\n"
        "    outlier_rows.append({'variable': column, 'lower': lower, 'upper': upper, 'possible_outliers': count})\n"
        "display(pd.DataFrame(outlier_rows))"
    ),
    md_cell(
        "**Valores atípicos (IQR):** no se detectaron valores fuera de los límites en las cuatro "
        "variables cuantitativas principales de suscripción. En Telco se detectaron 25 posibles "
        "valores atípicos de minutos diurnos y 335 observaciones altas de llamadas a servicio; "
        "se conservaron porque corresponden a valores observados relevantes."
    ),
    md_cell(
        "**Correlaciones de Pearson descriptivas:** uso semanal/churn "
        f"{correlations['subscription_usage_churn']:.3f}; recencia/churn "
        f"{correlations['subscription_recency_churn']:.3f}; tickets/churn "
        f"{correlations['subscription_tickets_churn']:.3f}; fallos de pago/churn "
        f"{correlations['subscription_payment_churn']:.3f}; uso semanal/recencia "
        f"{correlations['subscription_usage_recency']:.3f}; llamadas de servicio/churn en Telco "
        f"{correlations['telco_service_calls_churn']:.3f}; minutos diurnos/churn "
        f"{correlations['telco_day_minutes_churn']:.3f}. No implican causalidad."
    ),
    md_cell("## Momento 6. Hallazgos, respuesta y recomendaciones"),
    md_cell(
        "**Respuesta:** los datos muestran asociaciones de churn con bajo uso, inactividad, "
        "tickets y fallos de pago; en Telco, con llamadas de servicio y uso diurno alto. "
        "No permiten predecir el riesgo en los primeros 30 días ni validar un modelo.\n\n"
        "Recomendaciones: priorizar seguimiento de baja utilización e inactividad; revisar los "
        "casos con soporte reiterado y fallos de pago; y capturar eventos diarios para construir "
        "una ventana temporal de 30 días antes de evaluar un modelo."
    ),
    md_cell("## Momento 7. Informe analítico"),
    md_cell(
        "El informe completo está en `reports/analytical_report.md`; el PDF exportado está en "
        "`reports/analytical_report.pdf`. El diccionario completo está en `reports/data_dictionary.md`. "
        "Las ocho figuras se guardan en `reports/figures/`."
    ),
    md_cell("## Momento 8. Versionamiento y documentación"),
    md_cell(
        "El flujo Git del proyecto es `feature/analytical-report` → `develop` → `main`. "
        "La etiqueta `v1.0.0` se publicó. Los comandos de regeneración y validación están en `README.md`."
    ),
    md_cell("## Momento 9. Sustentación"),
    md_cell(
        "La presentación está en `reports/EV09_sustentacion.pptx`. El guion y las preguntas "
        "probables están en `docs/sustentacion_EV09.md`. Antes de sustentar, revisar que se "
        "pueden explicar las cifras, la tasa de churn, la decisión de no combinar los datasets "
        "y las limitaciones del análisis."
    ),
]

notebook = {
    "cells": cells,
    "metadata": {
        "kernelspec": {"display_name": "Python (proyecto-churn)", "language": "python", "name": "proyecto-churn"},
        "language_info": {"name": "python", "version": "3.11"},
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}
(ROOT / "notebooks" / "analytical_report.ipynb").write_text(
    json.dumps(notebook, ensure_ascii=False, indent=1),
    encoding="utf-8",
)

print("Created analytical_report.ipynb")
print("Created analytical_report.md")
print("Created analytical_report.pdf")
print("Created 8 figures")
