"""
Генерация диаграмм компьютерного зрения — ТОЛЬКО создание объекта, НЕ сохранение!
"""
import svgwrite
from .utils import get_theme_colors


def create_object_detection(width: int = 800, height: int = 600,
                            theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """Создание объекта изображения с боксами детектирования объектов"""
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=colors["background"]))

    # Заголовок
    dwg.add(dwg.text('Детектирование объектов', insert=(width/2, height*0.12), text_anchor="middle", font_size="24px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))
    dwg.add(dwg.text('Локализация + классификация на изображении', insert=(width/2, height*0.17), text_anchor="middle", font_size="16px", fill=colors["text"], font_family="Arial, sans-serif"))

    # Центральное "изображение" (абстрактная сцена)
    img_x, img_y = width/2, height*0.52
    img_width, img_height = 450, 320

    dwg.add(dwg.rect(
        insert=(img_x - img_width/2, img_y - img_height/2),
        size=(img_width, img_height),
        rx=8,
        fill=colors["secondary"],
        opacity=0.3,
        stroke=colors["text"],
        stroke_width=1.5
    ))

    # Боксы детектирования (разные цвета и позиции)
    boxes = [
        {"x": img_x - 150, "y": img_y - 80, "w": 90, "h": 110, "label": "Человек", "color": "#ff6b6b"},
        {"x": img_x - 50, "y": img_y - 100, "w": 70, "h": 60, "label": "Машина", "color": "#4ecdc4"},
        {"x": img_x + 60, "y": img_y - 70, "w": 80, "h": 90, "label": "Велосипед", "color": "#ffd166"},
        {"x": img_x + 140, "y": img_y - 40, "w": 60, "h": 70, "label": "Собака", "color": "#a78bfa"}
    ]

    for box in boxes:
        # Бокс
        dwg.add(dwg.rect(
            insert=(box["x"], box["y"]),
            size=(box["w"], box["h"]),
            fill="none",
            stroke=box["color"],
            stroke_width=3.0
        ))

        # Метка класса
        dwg.add(dwg.rect(
            insert=(box["x"], box["y"] - 28),
            size=(box["w"], 26),
            rx=4,
            fill=box["color"],
            stroke="none"
        ))
        dwg.add(dwg.text(
            box["label"],
            insert=(box["x"] + box["w"]/2, box["y"] - 12),
            text_anchor="middle",
            font_size="15px",
            fill=colors["background"] if box["color"] != "#a78bfa" else "#1e293b",
            font_family="Arial, sans-serif",
            font_weight="bold"
        ))

        # Уверенность (пример)
        dwg.add(dwg.text(
            '95%',
            insert=(box["x"] + box["w"] - 5, box["y"] - 5),
            text_anchor="end",
            font_size="12px",
            fill=box["color"],
            font_family="Arial, sans-serif"
        ))

    # Сетка для контекста (тонкие линии)
    grid_step = 45
    for i in range(-5, 6):
        x = img_x + i * grid_step
        if img_x - img_width/2 < x < img_x + img_width/2:
            dwg.add(dwg.line(
                start=(x, img_y - img_height/2),
                end=(x, img_y + img_height/2),
                stroke=colors["text"],
                stroke_width=0.5,
                opacity=0.2
            ))

    for i in range(-4, 5):
        y = img_y + i * grid_step
        if img_y - img_height/2 < y < img_y + img_height/2:
            dwg.add(dwg.line(
                start=(img_x - img_width/2, y),
                end=(img_x + img_width/2, y),
                stroke=colors["text"],
                stroke_width=0.5,
                opacity=0.2
            ))

    # Подпись внизу
    dwg.add(dwg.text('Одноэтапные детекторы (YOLO) — высокая скорость', insert=(width/2, height*0.88), text_anchor="middle", font_size="16px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))
    dwg.add(dwg.text('Двухэтапные детекторы (Faster R-CNN) — высокая точность', insert=(width/2, height*0.92), text_anchor="middle", font_size="16px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    return dwg
