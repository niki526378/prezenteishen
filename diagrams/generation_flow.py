"""
Генерация диаграмм потока генерации контента — ТОЛЬКО создание объекта, НЕ сохранение!
"""
import svgwrite
import random
from .utils import get_theme_colors


def create_generation_flow(width: int = 800, height: int = 600,
                           theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """Создание объекта диаграммы генерации: шум → генератор → реалистичное изображение"""
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=colors["background"]))

    # Маркер стрелки
    defs = dwg.defs
    arrow_marker = dwg.marker(insert=(5, 5), size=(10, 10), orient="auto", markerUnits="strokeWidth")
    arrow_marker.add(dwg.path(d="M 0 0 L 10 5 L 0 10 z", fill=colors["accent"]))
    defs.add(arrow_marker)
    marker_id = arrow_marker.get_id()

    # Заголовок
    dwg.add(dwg.text('Генерация контента с помощью ИИ', insert=(width/2, height*0.12), text_anchor="middle", font_size="24px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Шум (слева)
    noise_x, noise_y = width * 0.18, height * 0.5
    dwg.add(dwg.rect(
        insert=(noise_x - 70, noise_y - 70),
        size=(140, 140),
        rx=15,
        fill=colors["secondary"],
        stroke=colors["text"],
        stroke_width=1.5
    ))
    dwg.add(dwg.text('Шум', insert=(noise_x, noise_y - 30), text_anchor="middle", font_size="18px", fill=colors["text"], font_family="Arial, sans-serif", font_weight="bold"))

    # Случайные точки шума
    random.seed(42)
    for _ in range(60):
        px = noise_x - 60 + random.uniform(20, 100)
        py = noise_y - 60 + random.uniform(20, 100)
        dwg.add(dwg.circle(
            center=(px, py),
            r=random.uniform(1.5, 3.5),
            fill=colors["text"],
            opacity=0.7
        ))

    # Стрелка шум → генератор
    dwg.add(dwg.line(
        start=(noise_x + 70, noise_y),
        end=(width*0.42 - 70, noise_y),
        stroke=colors["accent"],
        stroke_width=3.0,
        marker_end=f"url(#{marker_id})"
    ))
    dwg.add(dwg.text('z ~ N(0,I)', insert=(width*0.30, noise_y - 25), text_anchor="middle", font_size="16px", fill=colors["text_secondary"], font_family="Arial, sans-serif", font_style="italic"))

    # Генератор (центр)
    gen_x, gen_y = width * 0.5, height * 0.5
    dwg.add(dwg.rect(
        insert=(gen_x - 80, gen_y - 80),
        size=(160, 160),
        rx=20,
        fill=colors["primary"],
        stroke=colors["accent"],
        stroke_width=3.0
    ))
    dwg.add(dwg.text('Генератор', insert=(gen_x, gen_y - 20), text_anchor="middle", font_size="20px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))
    dwg.add(dwg.text('G(z)', insert=(gen_x, gen_y + 20), text_anchor="middle", font_size="22px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold", font_style="italic"))

    # Стрелка генератор → изображение
    dwg.add(dwg.line(
        start=(gen_x + 80, gen_y),
        end=(width*0.78 - 70, gen_y),
        stroke=colors["accent"],
        stroke_width=3.0,
        marker_end=f"url(#{marker_id})"
    ))

    # Изображение (справа)
    img_x, img_y = width * 0.82, height * 0.5
    dwg.add(dwg.rect(
        insert=(img_x - 70, img_y - 70),
        size=(140, 140),
        rx=15,
        fill=colors["secondary"],
        stroke=colors["accent"],
        stroke_width=2.5
    ))
    dwg.add(dwg.text('Изображение', insert=(img_x, img_y - 30), text_anchor="middle", font_size="18px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Абстрактное изображение (круги и линии)
    dwg.add(dwg.circle(center=(img_x, img_y), r=40, fill="none", stroke=colors["accent"], stroke_width=2.5))
    dwg.add(dwg.line(start=(img_x - 30, img_y - 20), end=(img_x + 30, img_y - 20), stroke=colors["accent"], stroke_width=2.0))
    dwg.add(dwg.line(start=(img_x - 25, img_y + 10), end=(img_x + 25, img_y + 10), stroke=colors["accent"], stroke_width=2.0))
    dwg.add(dwg.circle(center=(img_x - 15, img_y - 10), r=5, fill=colors["accent"]))
    dwg.add(dwg.circle(center=(img_x + 15, img_y - 10), r=5, fill=colors["accent"]))

    # Подпись внизу
    dwg.add(dwg.text('Модели, обучающиеся распределению данных для создания новых, правдоподобных примеров', insert=(width/2, height*0.88), text_anchor="middle", font_size="15px", fill=colors["text"], font_family="Arial, sans-serif", font_style="italic"))

    return dwg
