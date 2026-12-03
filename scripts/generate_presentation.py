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


def add_bullets(slide, bullets):
    box = slide.shapes.add_textbox(Inches(0.9), Inches(1.25), Inches(11.5), Inches(5.25))
    frame = box.text_frame
    frame.clear()
    for index, bullet in enumerate(bullets):
        p = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
        p.text = bullet
        p.font.size = Pt(22)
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
    "Objetivo: identificar asociaciones entre interacción, uso y soporte con la cancelación.",
    "Pregunta: ¿qué patrones permiten anticipar el riesgo de cancelación?",
    "Los datos no contienen una ventana real y uniforme de 30 días.",
    "Alcance presentado: análisis descriptivo de comportamiento acumulado.",
])
add_footer(slide, 2)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "2. Datos y preparación")
add_bullets(slide, [
    "Suscripción: 2.800 filas y 19 columnas procesadas.",
    "Telco: 4.250 filas y 28 columnas procesadas.",
    "0 duplicados y 0 nulos en los archivos originales.",
    "Se normalizó churn a 0/1 y se conservaron banderas de calidad.",
    "Los datasets no se combinaron porque no tienen clave ni población común.",
])
add_footer(slide, 3)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "3. Hallazgos en suscripciones")
add_bullets(slide, [
    "Uso bajo: 76,3 % de cancelación.",
    "Uso medio: 52,3 %.",
    "Uso alto: 53,6 %.",
    "Recencia de 30 a 60 días: 66,0 % frente a 41,9 % en 0 a 14 días.",
])
slide.shapes.add_picture(
    str(ROOT / "reports" / "figures" / "subscription_usage_churn_bars.png"),
    Inches(7.7),
    Inches(1.45),
    width=Inches(4.8),
)
add_footer(slide, 4)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "4. Soporte y pagos")
add_bullets(slide, [
    "6 a 8 tickets: 65,3 % de churn.",
    "0 a 2 tickets: 49,3 %.",
    "2 a 5 fallos de pago: 66,1 %.",
    "0 a 1 fallos de pago: 39,9 %.",
])
slide.shapes.add_picture(
    str(ROOT / "reports" / "figures" / "subscription_support_tickets_bars.png"),
    Inches(7.7),
    Inches(1.45),
    width=Inches(4.8),
)
add_footer(slide, 5)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "5. Hallazgos en Telco")
add_bullets(slide, [
    "4 o más llamadas al servicio: 50,7 % de churn.",
    "0 a 1 llamadas: 10,9 %.",
    "2 a 3 llamadas: 11,0 %.",
    "Uso diurno alto: 48,9 %.",
])
slide.shapes.add_picture(
    str(ROOT / "reports" / "figures" / "telco_service_calls_churn_bars.png"),
    Inches(7.7),
    Inches(1.45),
    width=Inches(4.8),
)
add_footer(slide, 6)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "6. Respuesta, recomendaciones y límites")
add_bullets(slide, [
    "Los datos muestran asociaciones: bajo uso, inactividad, soporte acumulado y fallos de pago.",
    "No demuestran causalidad ni un modelo predictivo validado.",
    "Recomendación: seguimiento preventivo por segmentación y resolución de soporte.",
    "Próximo paso: capturar eventos diarios y construir una verdadera ventana de 30 días.",
    "Validar fuera de la muestra antes de desplegar reglas.",
])
add_footer(slide, 7)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "7. Uso responsable de la IA")
add_bullets(slide, [
    "Se usó Copilot SDK en VS Code para estructurar código y mejorar redacción.",
    "Se aplicaron contexto estructurado, restricciones, formato de salida y refinamiento iterativo.",
    "Toda cifra se recalculó desde los archivos Parquet.",
    "La IA no decidió qué datos usar ni qué conclusiones eran válidas.",
    "La bitácora documenta prompts, verificaciones y el error resuelto del kernel.",
])
add_footer(slide, 8)

prs.save(OUTPUT)
print(OUTPUT)
