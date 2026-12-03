from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "reports" / "EV09_sustentacion.pptx"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

BLUE = RGBColor(31, 78, 121)
LIGHT_BLUE = RGBColor(221, 235, 247)
DARK = RGBColor(31, 31, 31)
WHITE = RGBColor(255, 255, 255)
RED = RGBColor(192, 0, 0)


def add_title(slide, title):
    box = slide.shapes.add_textbox(Inches(0.7), Inches(0.35), Inches(12), Inches(0.7))
    frame = box.text_frame
    p = frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = BLUE


def add_footer(slide, number):
    box = slide.shapes.add_textbox(Inches(12), Inches(7), Inches(0.8), Inches(0.25))
    p = box.text_frame.paragraphs[0]
    p.text = str(number)
    p.font.size = Pt(10)
    p.font.color.rgb = DARK
    p.alignment = PP_ALIGN.RIGHT


def add_bullets(
    slide,
    bullets,
    font_size=22,
    x=0.9,
    y=1.25,
    width=11.5,
    height=5.25,
):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(width), Inches(height))
    frame = box.text_frame
    frame.clear()
    for index, bullet in enumerate(bullets):
        p = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
        p.text = bullet
        p.font.size = Pt(font_size)
        p.font.color.rgb = DARK
        p.level = 0
        p.space_after = Pt(12)


slide = prs.slides.add_slide(prs.slide_layouts[6])
background = slide.background.fill
background.solid()
background.fore_color.rgb = LIGHT_BLUE
title = slide.shapes.add_textbox(Inches(1), Inches(1.55), Inches(11.3), Inches(1.2))
p = title.text_frame.paragraphs[0]
p.text = "Churn en plataformas digitales"
p.font.size = Pt(36)
p.font.bold = True
p.font.color.rgb = BLUE
p.alignment = PP_ALIGN.CENTER
subtitle = slide.shapes.add_textbox(Inches(1), Inches(3), Inches(11.3), Inches(1.6))
frame = subtitle.text_frame
frame.text = "Informe analítico EV09\nNicolás Muñoz Hernández · Ficha 3223873"
for paragraph in frame.paragraphs:
    paragraph.font.size = Pt(22)
    paragraph.alignment = PP_ALIGN.CENTER

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "1. Problema y pregunta")
add_bullets(slide, [
    "Objetivo: describir patrones de uso, interacción y soporte asociados con el churn.",
    "Pregunta: ¿qué patrones se asocian con el churn en los dos datasets disponibles?",
    "No existe una ventana uniforme de primeros 30 días.",
    "No se entrenó ni validó un modelo predictivo.",
])
add_footer(slide, 2)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "2. Datos y preparación")
add_bullets(slide, [
    "Suscripción: 2.800 filas y 19 columnas procesadas.",
    "Telco: 4.250 filas y 28 columnas procesadas.",
    "0 nulos y 0 duplicados en entradas y Parquet procesados.",
    "churn se normalizó a 0/1; se conservaron banderas de calidad.",
    "Se analizaron por separado: no comparten clave ni población.",
])
add_footer(slide, 3)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "3. Hallazgos en suscripciones")
add_bullets(slide, [
    "Uso bajo: 399/523 clientes (76,3 %).",
    "Uso medio: 575/1.100 (52,3 %); alto: 631/1.177 (53,6 %).",
    "Recencia 30–60 días: 925/1.401 (66,0 %).",
    "Recencia 0–14 días: 297/709 (41,9 %).",
    "Son asociaciones descriptivas, no causas.",
], font_size=18, x=0.8, y=1.4, width=5.5, height=5.2)
slide.shapes.add_picture(
    str(ROOT / "reports" / "figures" / "subscription_usage_churn_bars.png"),
    Inches(6.65),
    Inches(1.55),
    width=Inches(5.9),
)
add_footer(slide, 4)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "4. Soporte y pagos")
add_bullets(slide, [
    "6–8 tickets: 603/924 clientes (65,3 %).",
    "0–2 tickets: 490/994 (49,3 %).",
    "2–5 fallos de pago: 1.231/1.862 (66,1 %).",
    "0–1 fallos: 374/938 (39,9 %).",
    "Revisar el soporte y el proceso de cobro.",
], font_size=18, x=0.8, y=1.4, width=5.5, height=5.2)
slide.shapes.add_picture(
    str(ROOT / "reports" / "figures" / "subscription_support_tickets_bars.png"),
    Inches(6.65),
    Inches(1.55),
    width=Inches(5.9),
)
add_footer(slide, 5)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "5. Hallazgos en Telco")
add_bullets(slide, [
    "4+ llamadas: 170/335 clientes (50,7 %).",
    "0–1 llamadas: 263/2.410 (10,9 %).",
    "2–3 llamadas: 165/1.505 (11,0 %).",
    "Uso diurno alto: 207/423 (48,9 %).",
    "La diferencia no demuestra causalidad.",
], font_size=18, x=0.8, y=1.4, width=5.5, height=5.2)
slide.shapes.add_picture(
    str(ROOT / "reports" / "figures" / "telco_service_calls_churn_bars.png"),
    Inches(6.65),
    Inches(1.55),
    width=Inches(5.9),
)
add_footer(slide, 6)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "6. Respuesta, recomendaciones y límites")
add_bullets(slide, [
    "Respuesta: bajo uso, inactividad, soporte y fallos de pago se asocian con churn.",
    "Priorizar seguimiento por bajo uso e inactividad; revisar clientes con 6+ tickets o 4+ llamadas.",
    "Revisar el proceso de cobro cuando hay 2+ fallos de pago.",
    "Capturar eventos diarios y validar umbrales con datos futuros.",
    "No se demuestra causalidad ni se validó un modelo predictivo.",
], font_size=19)
add_footer(slide, 7)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "7. Prompt, refinamiento y verificación")
add_bullets(slide, [
    "Inicio · P01: la pregunta original «menciona los primeros 30 días»; pide «Reformula el alcance como análisis descriptivo».",
    "Refinamiento · P05: «Calcula la tasa como media de churn 0/1 e incluye denominadores».",
    "Verificación · P08: «Para cada cifra, verifica que haya una salida correspondiente en el notebook».",
    "Los extractos son literales; los prompts completos están en prompts.md.",
    "Notebook: 10 celdas de código ejecutadas, sin errores guardados.",
], font_size=17, x=0.9, y=1.3, width=11.5, height=5.5)
add_footer(slide, 8)

prs.save(OUTPUT)
print(OUTPUT)
