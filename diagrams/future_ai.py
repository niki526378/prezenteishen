# diagrams/future_ai.py
import svgwrite
from .utils import get_theme_colors

def create_future_ai_architecture(width: int = 800, height: int = 600,
                                 theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=colors["background"]))

    # Заголовок
    dwg.add(dwg.text('Архитектура ИИ следующего поколения',
                     insert=(width/2, 60),
                     text_anchor="middle",
                     font_size="22px",
                     fill=colors["accent"],
                     font_family="Arial, sans-serif",
                     font_weight="bold"))

    # Абстрактный силуэт нейросети с модулями
    center_x, center_y = width/2, height/2
    dwg.add(dwg.ellipse(center=(center_x, center_y), r=(180, 220), fill="none", stroke=colors["accent"], stroke_width=2, opacity=0.6))

    modules = [
        ("🧠 Эффективность", center_x - 100, center_y - 80),
        ("🔍 Интерпретируемость", center_x + 100, center_y - 80),
        ("🔄 Мультимодальность", center_x - 100, center_y + 80),
        ("⚖️ Этичность", center_x + 100, center_y + 80),
    ]

    for label, x, y in modules:
        dwg.add(dwg.circle(center=(x, y), r=35, fill=colors["secondary"], stroke=colors["accent"], stroke_width=1.5))
        dwg.add(dwg.text(label.split()[0], insert=(x, y - 8), text_anchor="middle", font_size="24px", fill=colors["accent"]))
        dwg.add(dwg.text(" ".join(label.split()[1:]), insert=(x, y + 18), text_anchor="middle", font_size="12px", fill=colors["text"]))

    # Соединения
    for i in range(len(modules)):
        x1, y1 = modules[i][1], modules[i][2]
        x2, y2 = center_x, center_y
        dwg.add(dwg.line(start=(x1, y1), end=(x2, y2), stroke=colors["accent"], stroke_width=1.2, opacity=0.5))

    return dwg
