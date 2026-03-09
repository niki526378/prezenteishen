"""
Генерация диаграмм потоков данных — ТОЛЬКО создание объекта, НЕ сохранение!
"""
import svgwrite
from .utils import get_theme_colors


def create_flow_diagram(width: int = 800, height: int = 600,
                        theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """Создание объекта диаграммы потока: вход → анализ → решение → действие"""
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
    dwg.add(dwg.text('Поток обработки данных', insert=(width/2, height*0.12), text_anchor="middle", font_size="24px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Этапы потока (горизонтально)
    stages = [
        ("Вход", "Данные", width*0.15),
        ("Анализ", "Модель", width*0.38),
        ("Решение", "Логика", width*0.62),
        ("Действие", "Результат", width*0.85)
    ]

    stage_height = 140
    stage_width = 120
    y_center = height * 0.5

    for i, (title, subtitle, x) in enumerate(stages):
        # Прямоугольник этапа
        dwg.add(dwg.rect(
            insert=(x - stage_width/2, y_center - stage_height/2),
            size=(stage_width, stage_height),
            rx=15,
            fill=colors["primary"],
            stroke=colors["accent"],
            stroke_width=2.5
        ))

        # Заголовок этапа
        dwg.add(dwg.text(
            title,
            insert=(x, y_center - 30),
            text_anchor="middle",
            font_size="20px",
            fill=colors["accent"],
            font_family="Arial, sans-serif",
            font_weight="bold"
        ))

        # Подзаголовок
        dwg.add(dwg.text(
            subtitle,
            insert=(x, y_center + 10),
            text_anchor="middle",
            font_size="16px",
            fill=colors["text"],
            font_family="Arial, sans-serif"
        ))

        # Стрелка к следующему этапу
        if i < len(stages) - 1:
            next_x = stages[i+1][2]
            dwg.add(dwg.line(
                start=(x + stage_width/2 + 10, y_center),
                end=(next_x - stage_width/2 - 10, y_center),
                stroke=colors["accent"],
                stroke_width=3.0,
                marker_end=f"url(#{marker_id})"
            ))

    # Формула внизу
    dwg.add(dwg.rect(
        insert=(width*0.2, height*0.82),
        size=(width*0.6, 50),
        rx=12,
        fill=colors["secondary"],
        opacity=0.35
    ))
    dwg.add(dwg.text(
        'IS = f(Data, Knowledge, Reasoning)',
        insert=(width/2, height*0.855),
        text_anchor="middle",
        font_size="20px",
        fill=colors["accent"],
        font_family="Arial, sans-serif"
    ))

    return dwg
