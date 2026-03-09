"""
Генерация диаграмм сегментации изображений — ТОЛЬКО создание объекта, НЕ сохранение!
"""
import svgwrite
from .utils import get_theme_colors


def create_segmentation_comparison(width: int = 800, height: int = 600,
                                   theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """Создание объекта сравнения семантической и инстанс-сегментации"""
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=colors["background"]))

    # Заголовок
    dwg.add(dwg.text('Сегментация изображений', insert=(width/2, height*0.10), text_anchor="middle", font_size="24px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Три колонки
    cols = [
        ("Оригинал", width*0.20),
        ("Семантическая", width*0.50),
        ("Инстанс", width*0.80)
    ]

    img_size = 180
    img_y = height * 0.45

    for title, x in cols:
        # Заголовок колонки
        dwg.add(dwg.text(
            title,
            insert=(x, img_y - img_size/2 - 30),
            text_anchor="middle",
            font_size="19px",
            fill=colors["accent"] if title != "Оригинал" else colors["text"],
            font_family="Arial, sans-serif",
            font_weight="bold"
        ))

        # Квадрат изображения
        dwg.add(dwg.rect(
            insert=(x - img_size/2, img_y - img_size/2),
            size=(img_size, img_size),
            rx=8,
            fill=colors["secondary"],
            stroke=colors["text"],
            stroke_width=1.5
        ))

        if title == "Оригинал":
            # Абстрактная сцена с объектами
            dwg.add(dwg.circle(center=(x - 40, img_y - 30), r=25, fill="none", stroke=colors["text"], stroke_width=1.5))
            dwg.add(dwg.circle(center=(x + 40, img_y - 30), r=22, fill="none", stroke=colors["text"], stroke_width=1.5))
            dwg.add(dwg.rect(insert=(x - 50, img_y + 10), size=(100, 40), rx=5, fill="none", stroke=colors["text"], stroke_width=1.5))
            dwg.add(dwg.line(start=(x - 40, img_y + 20), end=(x + 40, img_y + 20), stroke=colors["text"], stroke_width=1.0))
            dwg.add(dwg.text('Сцена', insert=(x, img_y + img_size/2 + 15), text_anchor="middle", font_size="15px", fill=colors["text"], font_family="Arial, sans-serif"))

        elif title == "Семантическая":
            # Цветные области без различения объектов
            dwg.add(dwg.rect(insert=(x - img_size/2 + 5, img_y - img_size/2 + 5), size=(img_size - 10, img_size/3), fill="#3b82f6", opacity=0.7))
            dwg.add(dwg.rect(insert=(x - img_size/2 + 5, img_y - img_size/6), size=(img_size - 10, img_size/3), fill="#10b981", opacity=0.7))
            dwg.add(dwg.rect(insert=(x - img_size/2 + 5, img_y + img_size/6), size=(img_size - 10, img_size/3 - 5), fill="#f59e0b", opacity=0.7))
            dwg.add(dwg.text('Классы', insert=(x, img_y + img_size/2 + 15), text_anchor="middle", font_size="15px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))
            dwg.add(dwg.text('(без разделения)', insert=(x, img_y + img_size/2 + 35), text_anchor="middle", font_size="12px", fill=colors["text_secondary"], font_family="Arial, sans-serif", font_style="italic"))

        else:  # Инстанс
            # Различные маски для каждого объекта
            dwg.add(dwg.path(d=f"M {x-60},{img_y-20} Q {x-20},{img_y-50} {x+20},{img_y-20} T {x+60},{img_y-20}", fill="#3b82f6", opacity=0.8, stroke=colors["background"], stroke_width=1.5))
            dwg.add(dwg.ellipse(center=(x - 30, img_y + 30), r=(25, 18), fill="#10b981", opacity=0.8, stroke=colors["background"], stroke_width=1.5))
            dwg.add(dwg.ellipse(center=(x + 30, img_y + 30), r=(22, 16), fill="#f59e0b", opacity=0.8, stroke=colors["background"], stroke_width=1.5))
            dwg.add(dwg.text('Инстансы', insert=(x, img_y + img_size/2 + 15), text_anchor="middle", font_size="15px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))
            dwg.add(dwg.text('(разделение)', insert=(x, img_y + img_size/2 + 35), text_anchor="middle", font_size="12px", fill=colors["text_secondary"], font_family="Arial, sans-serif", font_style="italic"))

    # Стрелки между колонками
    arrow_y = img_y + img_size/2 + 60
    for i in range(len(cols) - 1):
        x1 = cols[i][1]
        x2 = cols[i+1][1]
        dwg.add(dwg.line(
            start=(x1 + img_size/2 + 15, arrow_y),
            end=(x2 - img_size/2 - 15, arrow_y),
            stroke=colors["accent"],
            stroke_width=2.5
        ))
        dwg.add(dwg.polygon(
            points=[(x2 - img_size/2 - 15, arrow_y), (x2 - img_size/2 - 25, arrow_y - 5), (x2 - img_size/2 - 25, arrow_y + 5)],
            fill=colors["accent"]
        ))

    # Пояснение внизу
    dwg.add(dwg.rect(insert=(width*0.08, height*0.86), size=(width*0.84, 55), rx=10, fill=colors["secondary"], opacity=0.35))
    dwg.add(dwg.text('Семантическая: каждый пиксель → класс | Инстанс: каждый объект → уникальная маска', insert=(width/2, height*0.895), text_anchor="middle", font_size="16px", fill=colors["accent"], font_family="Arial, sans-serif"))

    return dwg
