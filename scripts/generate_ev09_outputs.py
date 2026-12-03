from pathlib import Path
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer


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
    values = table[column].mul(100)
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
ax.axvline(subscription["avg_weekly_usage_hours"].mean(), color="#C00000", linestyle="--", label=f"Media: {subscription['avg_weekly_usage_hours'].mean():.1f} h")
ax.axvline(subscription["avg_weekly_usage_hours"].median(), color="#70AD47", linestyle="-.", label=f"Mediana: {subscription['avg_weekly_usage_hours'].median():.1f} h")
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

correlations = {
    "subscription_usage_churn": subscription[["avg_weekly_usage_hours", "churn"]].corr().iloc[0, 1],
    "telco_service_calls_churn": telco[["number_customer_service_calls", "churn"]].corr().iloc[0, 1],
    "telco_day_minutes_churn": telco[["total_day_minutes", "churn"]].corr().iloc[0, 1],
}

markdown = f"""# Informe analítico: churn en plataformas digitales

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

- Suscripción SaaS sintético: 2.800 filas y 19 columnas procesadas.
- Telco: 4.250 filas y 28 columnas procesadas.
- Los datos procesados se conservaron por separado porque no comparten llave ni representan una misma población.

### 4.2 Preparación y calidad

Se verificaron 0 duplicados exactos y 0 nulos en los archivos originales. Se normalizó `churn` a 0/1, `signup_date` se convirtió a fecha, se conservaron banderas de calidad y se eliminaron variables redundantes. Dos registros de Telco tienen cero minutos diurnos y se conservaron con la bandera `zero_day_usage`. El dataset sintético de suscripción presenta inconsistencia entre `tenure_months` y `signup_date`.

### 4.3 Diccionario resumido

| Dataset | Variable | Tipo Pandas | Tipo estadístico | Unidad |
|---|---|---|---|---|
| Suscripción | `avg_weekly_usage_hours` | float64 | Continua | Horas |
| Suscripción | `last_login_days_ago` | int8 | Discreta | Días |
| Suscripción | `support_tickets` | int8 | Discreta | Tickets |
| Suscripción | `payment_failures` | int8 | Discreta | Fallos |
| Suscripción | `plan_type` | category | Nominal | Plan |
| Suscripción | `churn` | int8 | Nominal binaria | 0/1 |
| Telco | `number_customer_service_calls` | int8 | Discreta | Llamadas |
| Telco | `total_day_minutes` | float64 | Continua | Minutos |
| Telco | `churn` | int8 | Nominal binaria | 0/1 |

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

### 6.5 Telco

![Churn por llamadas](figures/telco_service_calls_churn_bars.png)

**Figura 5.** El grupo con 4 o más llamadas al servicio al cliente registró 50,7 % de churn frente a 10,9 % y 11,0 % en los grupos con menos llamadas.

![Minutos diurnos](figures/telco_day_minutes_boxplot.png)

**Figura 6.** La distribución de minutos diurnos difiere según el estado de churn. La correlación descriptiva entre minutos diurnos y churn fue {correlations['telco_day_minutes_churn']:.3f}. La tasa de cancelación fue 48,9 % en el grupo de uso diurno alto, frente a 11,9 % y 9,4 % en bajo y medio.

Las correlaciones observadas fueron: uso semanal-suscripción y churn {correlations['subscription_usage_churn']:.3f}; llamadas de soporte y churn {correlations['telco_service_calls_churn']:.3f}; minutos diurnos y churn {correlations['telco_day_minutes_churn']:.3f}. Estas magnitudes muestran asociación en los datos, no causalidad ni capacidad predictiva probada.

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

OpenAI. (2026). *Copilot SDK en VS Code* [Asistente de inteligencia artificial]. Uso interno del proyecto. (Completar versión o modelo exacto utilizado).

Pandas development team. (2026). *Pandas documentation*. https://pandas.pydata.org/docs/

Matplotlib development team. (2026). *Matplotlib documentation*. https://matplotlib.org/stable/

Dataset de suscripción SaaS sintético. `customer_subscription_churn_usage_patterns.csv`, incluido en el repositorio del proyecto.

Dataset Telco. `churn.csv`, incluido en el repositorio del proyecto.
"""

(ROOT / "reports" / "analytical_report.md").write_text(markdown, encoding="utf-8")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleCenter", parent=styles["Title"], alignment=TA_CENTER))
doc = SimpleDocTemplate(
    str(ROOT / "reports" / "analytical_report.pdf"),
    pagesize=letter,
    rightMargin=1.8 * cm,
    leftMargin=1.8 * cm,
    topMargin=1.8 * cm,
    bottomMargin=1.8 * cm,
)
story = []
for block in markdown.split("\n\n"):
    text = block.strip()
    if not text:
        continue
    if text.startswith("# ") and "\n" not in text:
        story.append(Paragraph(text[2:], styles["TitleCenter"]))
    elif text.startswith("## "):
        story.append(Spacer(1, 10))
        story.append(Paragraph(text[3:], styles["Heading1"]))
    elif text.startswith("### "):
        story.append(Spacer(1, 6))
        story.append(Paragraph(text[4:], styles["Heading2"]))
    elif text.startswith("!["):
        continue
    else:
        text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        story.append(Paragraph(text.replace("\n", "<br/>"), styles["BodyText"]))
        story.append(Spacer(1, 4))
doc.build(story)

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
    md_cell("# Informe analítico de churn en plataformas digitales\n\nAprendiz: Nicolás Muñoz Hernández · Ficha 3223873"),
    md_cell("## 1. Carga y validación"),
    code_cell("from pathlib import Path\nimport pandas as pd\nimport matplotlib.pyplot as plt\n\nROOT = next((p for p in [Path('..'), Path('.')] if (p / 'data' / 'processed').exists()), None)\nassert ROOT is not None\nsubscription = pd.read_parquet(ROOT / 'data' / 'processed' / 'subscription_features.parquet')\ntelco = pd.read_parquet(ROOT / 'data' / 'processed' / 'telco_features.parquet')\nprint(subscription.shape, telco.shape)\nsubscription.info()\ntelco.info()"),
    md_cell("## 2. Diccionario resumido y limpieza verificada"),
    code_cell("print(subscription.columns.tolist())\nprint(telco.columns.tolist())\nprint('Duplicados suscripción:', subscription.duplicated().sum())\nprint('Nulos suscripción:', subscription.isna().sum().sum())\nprint('Duplicados Telco:', telco.duplicated().sum())\nprint('Nulos Telco:', telco.isna().sum().sum())"),
    md_cell("## 3. Análisis univariado"),
    code_cell("quantitative = ['avg_weekly_usage_hours', 'last_login_days_ago', 'support_tickets', 'payment_failures']\nprint(subscription[quantitative].describe())\nfor column in ['plan_type', 'churn']:\n    print('\\n', column)\n    print(subscription[column].value_counts())\n    print(subscription[column].value_counts(normalize=True).mul(100).round(2))"),
    md_cell("**Interpretación:** el uso medio es 12,89 horas y la mediana 12,80; el último inicio de sesión tiene mediana de 30 días."),
    md_cell("## 4. Análisis bivariado y por segmentos"),
    code_cell("usage = subscription.groupby('usage_group', observed=True)['churn'].agg(clientes='size', cancelaciones='sum', churn_mean='mean')\nrecency = subscription.groupby('recency_group', observed=True)['churn'].agg(clientes='size', cancelaciones='sum', churn_mean='mean')\ntickets = subscription.groupby('tickets_group', observed=True)['churn'].agg(clientes='size', cancelaciones='sum', churn_mean='mean')\npayments = subscription.groupby('payment_group', observed=True)['churn'].agg(clientes='size', cancelaciones='sum', churn_mean='mean')\nprint('Uso\\n', usage.assign(tasa_pct=(usage.churn_mean*100).round(1)))\nprint('Recencia\\n', recency.assign(tasa_pct=(recency.churn_mean*100).round(1)))\nprint('Tickets\\n', tickets.assign(tasa_pct=(tickets.churn_mean*100).round(1)))\nprint('Pagos\\n', payments.assign(tasa_pct=(payments.churn_mean*100).round(1)))"),
    code_cell("service_calls = telco.groupby('service_calls_group', observed=True)['churn'].agg(clientes='size', cancelaciones='sum', churn_mean='mean')\nday_usage = telco.groupby('day_usage_group', observed=True)['churn'].agg(clientes='size', cancelaciones='sum', churn_mean='mean')\nprint('Llamadas\\n', service_calls.assign(tasa_pct=(service_calls.churn_mean*100).round(1)))\nprint('Uso diurno\\n', day_usage.assign(tasa_pct=(day_usage.churn_mean*100).round(1)))"),
    md_cell("**Interpretación:** las mayores diferencias aparecen en uso bajo, recencia larga, muchos tickets, fallos de pago, muchas llamadas y uso diurno alto."),
    md_cell("## 5. Correlaciones descriptivas"),
    code_cell("print('Uso vs churn:', subscription[['avg_weekly_usage_hours', 'churn']].corr().iloc[0,1])\nprint('Llamadas vs churn:', telco[['number_customer_service_calls', 'churn']].corr().iloc[0,1])\nprint('Uso diurno vs churn:', telco[['total_day_minutes', 'churn']].corr().iloc[0,1])"),
    md_cell("## 6. Visualizaciones"),
    code_cell("from IPython.display import Image, display\nfor name in ['subscription_weekly_usage_histogram.png','subscription_usage_churn_bars.png','subscription_recency_churn_bars.png','subscription_support_tickets_bars.png','telco_service_calls_churn_bars.png','telco_day_minutes_boxplot.png']:\n    display(Image(filename=str(ROOT / 'reports' / 'figures' / name)))"),
    md_cell("## 7. Hallazgos y respuesta"),
    md_cell("Los datos muestran asociaciones entre cancelación y bajo uso, mayor inactividad, más tickets o llamadas de soporte y fallos de pago. No permiten afirmar causalidad ni validar predicción ni una ventana real de 30 días."),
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
print("Created 6 figures")
