# diagrams/trends.py
import svgwrite
from .utils import get_theme_colors
import math

def create_trends_diagram(width: int = 800, height: int = 600,
                          theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=colors["background"]))

    dwg.add(dwg.text('Ключевые тренды развития ИИ',
                     insert=(width/2, 60),
                     text_anchor="middle",
                     font_size="24px",
                     fill=colors["accent"],
                     font_family="Arial, sans-serif",
                     font_weight="bold"))

    center_x, center_y = width/2, height/2
    radius = 160
    trends = [
        ("Эффективность", 0),
        ("Интерпретируемость", 1.57),
        ("Мультимодальность", 3.14),
        ("Этика", 4.71),
    ]

    for i, (label, angle) in enumerate(trends):
        x = center_x + radius * 0.9 * math.cos(angle)
        y = center_y + radius * 0.9 * math.sin(angle)

        # Круг-иконка
        dwg.add(dwg.circle(center=(x, y), r=40, fill=colors["primary"], stroke=colors["accent"], stroke_width=2))
        dwg.add(dwg.text(label[:4], insert=(x, y - 8), text_anchor="middle", font_size="14px", fill=colors["accent"], font_weight="bold"))
        dwg.add(dwg.text(label[4:], insert=(x, y + 10), text_anchor="middle", font_size="12px", fill=colors["text"]))

    # Центральный круг
    dwg.add(dwg.circle(center=(center_x, center_y), r=60, fill=colors["secondary"], stroke=colors["accent"], stroke_width=2.5))
    dwg.add(dwg.text('ИИ', insert=(center_x, center_y + 5), text_anchor="middle", font_size="20px", fill=colors["accent"], font_weight="bold"))

    return dwg
