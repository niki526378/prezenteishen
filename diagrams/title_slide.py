"""
ДИАГНОСТИЧЕСКАЯ ВЕРСИЯ: титульная диаграмма с крестом и координатами
Используйте эту версию для выявления проблемы с обрезкой/рамкой
"""
import svgwrite
from .utils import get_theme_colors

def create_title_ai_diagram(width: int = 760, height: int = 950,
                           theme: str = "light_gradient") -> svgwrite.Drawing:
    """
    Диагностическая версия с крестом и координатами для выявления проблемы с обрезкой
    """
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))

    # Фон с градиентом
    gradient = dwg.defs.add(dwg.linearGradient(id="bg_grad", x1="0%", y1="0%", x2="0%", y2="100%"))
    gradient.add_stop_color(offset="0%", color=colors["gradient_start"], opacity="1")
    gradient.add_stop_color(offset="100%", color=colors["gradient_end"], opacity="1")
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=f"url(#bg_grad)"))

    # === ДИАГНОСТИЧЕСКИЙ КРЕСТ В ЦЕНТРЕ ===
    center_x = width / 2
    center_y = height / 2

    # Горизонтальная линия (ось X)
    dwg.add(dwg.line(
        start=(0, center_y),
        end=(width, center_y),
        stroke="#ff0000",  # ЯРКО-КРАСНЫЙ для видимости
        stroke_width=2.0,
        stroke_dasharray="5,5"
    ))

    # Вертикальная линия (ось Y)
    dwg.add(dwg.line(
        start=(center_x, 0),
        end=(center_x, height),
        stroke="#ff0000",  # ЯРКО-КРАСНЫЙ
        stroke_width=2.0,
        stroke_dasharray="5,5"
    ))

    # Метка центра
    dwg.add(dwg.circle(
        center=(center_x, center_y),
        r=8,
        fill="#ff0000",
        stroke="#ffffff",
        stroke_width=2.0
    ))
    dwg.add(dwg.text(
        f"центр ({int(center_x)}, {int(center_y)})",
        insert=(center_x + 15, center_y - 10),
        text_anchor="start",
        font_size="14px",
        fill="#ff0000",
        font_family="monospace",
        font_weight="bold"
    ))

    # === МЕТКИ ПО КРАЯМ ХОЛСТА (диагностика обрезки) ===
    # Верхний левый угол
    dwg.add(dwg.text(
        "(0, 0) ← ВЕРХНИЙ ЛЕВЫЙ УГОЛ",
        insert=(15, 25),
        text_anchor="start",
        font_size="16px",
        fill="#00ff00",
        font_family="monospace",
        font_weight="bold"
    ))

    # Верхний правый угол
    dwg.add(dwg.text(
        f"({width}, 0) → ВЕРХНИЙ ПРАВЫЙ",
        insert=(width - 15, 25),
        text_anchor="end",
        font_size="16px",
        fill="#00ff00",
        font_family="monospace",
        font_weight="bold"
    ))

    # Нижний левый угол
    dwg.add(dwg.text(
        f"(0, {height}) ← НИЖНИЙ ЛЕВЫЙ",
        insert=(15, height - 15),
        text_anchor="start",
        font_size="16px",
        fill="#00ff00",
        font_family="monospace",
        font_weight="bold"
    ))

    # Нижний правый угол
    dwg.add(dwg.text(
        f"({width}, {height}) → НИЖНИЙ ПРАВЫЙ",
        insert=(width - 15, height - 15),
        text_anchor="end",
        font_size="16px",
        fill="#00ff00",
        font_family="monospace",
        font_weight="bold"
    ))

    # === СЕТКА КООРДИНАТ С ШАГОМ 100 ПИКСЕЛЕЙ ===
    grid_step = 100
    grid_color = "#ff8800"

    # Вертикальные линии сетки
    for x in range(0, width + 1, grid_step):
        dwg.add(dwg.line(
            start=(x, center_y - 15),
            end=(x, center_y + 15),
            stroke=grid_color,
            stroke_width=1.0
        ))
        dwg.add(dwg.text(
            str(x),
            insert=(x, center_y - 20),
            text_anchor="middle",
            font_size="12px",
            fill=grid_color,
            font_family="monospace"
        ))

    # Горизонтальные линии сетки
    for y in range(0, height + 1, grid_step):
        dwg.add(dwg.line(
            start=(center_x - 15, y),
            end=(center_x + 15, y),
            stroke=grid_color,
            stroke_width=1.0
        ))
        dwg.add(dwg.text(
            str(y),
            insert=(center_x + 20, y + 4),
            text_anchor="start",
            font_size="12px",
            fill=grid_color,
            font_family="monospace"
        ))

    # === ПОПЫТКА НАРИСОВАТЬ РАМКУ (ДИАГНОСТИКА) ===
    # Вариант 1: рамка точно по краю (должна обрезаться)
    dwg.add(dwg.rect(
        insert=(0, 0),
        size=(width, height),
        fill="none",
        stroke="#ff00ff",  # ФИОЛЕТОВЫЙ — если видна, значит НЕ обрезается
        stroke_width=6.0,
        rx=0,
        opacity=0.9
    ))

    # Вариант 2: рамка с отступом 10 пикселей (должна быть видна)
    dwg.add(dwg.rect(
        insert=(10, 10),
        size=(width - 20, height - 20),
        fill="none",
        stroke="#00ffff",  # БИРЮЗОВЫЙ — контрольная рамка
        stroke_width=4.0,
        rx=8,
        opacity=0.9
    ))

    # === ОСНОВНОЕ СОДЕРЖИМОЕ (без изменений) ===
    brain_center_x = width / 2
    brain_center_y = height * 0.45

    dwg.add(dwg.ellipse(
        center=(brain_center_x - 35, brain_center_y),
        r=(55, 75),
        fill="none",
        stroke=colors["accent"],
        stroke_width=2.5,
        opacity=0.9
    ))
    dwg.add(dwg.ellipse(
        center=(brain_center_x + 35, brain_center_y),
        r=(55, 75),
        fill="none",
        stroke=colors["accent"],
        stroke_width=2.5,
        opacity=0.9
    ))

    dwg.add(dwg.rect(
        insert=(brain_center_x - 15, brain_center_y - 12),
        size=(30, 24),
        rx=12,
        fill=colors["accent"],
        opacity=0.7
    ))

    for i in range(5):
        offset = i * 25 - 50
        dwg.add(dwg.path(
            d=f"M {brain_center_x - 85 + offset},{brain_center_y - 40} "
              f"Q {brain_center_x - 75 + offset},{brain_center_y - 25} "
              f"{brain_center_x - 65 + offset},{brain_center_y - 40}",
            stroke=colors["accent"],
            stroke_width=1.5,
            fill="none",
            opacity=0.6
        ))
        dwg.add(dwg.path(
            d=f"M {brain_center_x + 85 - offset},{brain_center_y - 40} "
              f"Q {brain_center_x + 75 - offset},{brain_center_y - 25} "
              f"{brain_center_x + 65 - offset},{brain_center_y - 40}",
            stroke=colors["accent"],
            stroke_width=1.5,
            fill="none",
            opacity=0.6
        ))

    nodes = [
        (brain_center_x - 180, brain_center_y - 100),
        (brain_center_x - 150, brain_center_y + 80),
        (brain_center_x + 150, brain_center_y - 120),
        (brain_center_x + 170, brain_center_y + 60),
        (brain_center_x - 50, brain_center_y - 180),
        (brain_center_x + 50, brain_center_y + 150)
    ]

    for x, y in nodes:
        dwg.add(dwg.line(
            start=(x, y),
            end=(brain_center_x, brain_center_y),
            stroke=colors["secondary"],
            stroke_width=1.8,
            opacity=0.5
        ))
        dwg.add(dwg.circle(
            center=(x, y),
            r=12,
            fill=colors["primary"],
            stroke=colors["accent"],
            stroke_width=1.5
        ))
        signal_x = x + (brain_center_x - x) * 0.3
        signal_y = y + (brain_center_y - y) * 0.3
        dwg.add(dwg.circle(
            center=(signal_x, signal_y),
            r=4,
            fill=colors["accent"],
            opacity=0.9
        ))

    level1_y = height * 0.72
    dwg.add(dwg.rect(
        insert=(width*0.15, level1_y - 25),
        size=(width*0.70, 50),
        rx=14,
        fill=colors["primary"],
        stroke=colors["accent"],
        stroke_width=2.0
    ))
    dwg.add(dwg.text(
        "Искусственный интеллект (ИИ)",
        insert=(width/2, level1_y + 5),
        text_anchor="middle",
        font_size="24px",
        fill=colors["accent"],
        font_family="Arial, sans-serif",
        font_weight="bold"
    ))

    dwg.add(dwg.line(
        start=(width/2, level1_y + 25),
        end=(width/2, level1_y + 60),
        stroke=colors["accent"],
        stroke_width=2.0
    ))
    dwg.add(dwg.polygon(
        points=[(width/2, level1_y + 60), (width/2 - 6, level1_y + 50), (width/2 + 6, level1_y + 50)],
        fill=colors["accent"]
    ))

    level2_y = level1_y + 90
    dwg.add(dwg.rect(
        insert=(width*0.15, level2_y - 25),
        size=(width*0.70, 50),
        rx=14,
        fill=colors["secondary"],
        stroke=colors["accent"],
        stroke_width=1.8
    ))
    dwg.add(dwg.text(
        "Интеллектуальные системы",
        insert=(width/2, level2_y + 5),
        text_anchor="middle",
        font_size="24px",
        fill=colors["text"],
        font_family="Arial, sans-serif",
        font_weight="bold"
    ))

    branch_y = level2_y + 85
    branch_offset = width * 0.22

    dwg.add(dwg.line(
        start=(width/2, level2_y + 25),
        end=(width/2 - branch_offset, branch_y - 25),
        stroke=colors["accent"],
        stroke_width=1.8,
        stroke_dasharray="4,3"
    ))
    dwg.add(dwg.rect(
        insert=(width/2 - branch_offset - 90, branch_y - 25),
        size=(180, 50),
        rx=12,
        fill=colors["secondary"],
        stroke=colors["text"],
        stroke_width=1.5
    ))
    dwg.add(dwg.text(
        "Символьный",
        insert=(width/2 - branch_offset, branch_y - 5),
        text_anchor="middle",
        font_size="24px",
        fill=colors["text"],
        font_family="Arial, sans-serif",
        font_weight="bold"
    ))
    dwg.add(dwg.text(
        "(дедуктивный)",
        insert=(width/2 - branch_offset, branch_y + 16),
        text_anchor="middle",
        font_size="24px",
        fill=colors["text_secondary"],
        font_family="Arial, sans-serif",
        font_style="italic"
    ))

    dwg.add(dwg.line(
        start=(width/2, level2_y + 25),
        end=(width/2 + branch_offset, branch_y - 25),
        stroke=colors["accent"],
        stroke_width=1.8,
        stroke_dasharray="4,3"
    ))
    dwg.add(dwg.rect(
        insert=(width/2 + branch_offset - 90, branch_y - 25),
        size=(180, 50),
        rx=12,
        fill=colors["secondary"],
        stroke=colors["text"],
        stroke_width=1.5
    ))
    dwg.add(dwg.text(
        "Индуктивный",
        insert=(width/2 + branch_offset, branch_y - 5),
        text_anchor="middle",
        font_size="24px",
        fill=colors["text"],
        font_family="Arial, sans-serif",
        font_weight="bold"
    ))
    dwg.add(dwg.text(
        "(нейросети)",
        insert=(width/2 + branch_offset, branch_y + 16),
        text_anchor="middle",
        font_size="24px",
        fill=colors["text_secondary"],
        font_family="Arial, sans-serif",
        font_style="italic"
    ))

    title_y = height * 0.12
    dwg.add(dwg.text(
        "Интеллектуальные системы",
        insert=(width/2, title_y - 5),
        text_anchor="middle",
        font_size="32px",
        fill=colors["accent"],
        font_family="Arial, sans-serif",
        font_weight="bold"
    ))
    dwg.add(dwg.text(
        "и искусственный интеллект",
        insert=(width/2, title_y + 28),
        text_anchor="middle",
        font_size="32px",
        fill=colors["accent"],
        font_family="Arial, sans-serif",
        font_weight="bold"
    ))

    import random
    random.seed(42)
    for i in range(35):
        px = 20 + random.random() * (width - 40)
        py = 50 + random.random() * (height - 100)
        size = 1.0 + random.random() * 2.5
        opacity = 0.15 + random.random() * 0.35
        dwg.add(dwg.circle(
            center=(px, py),
            r=size,
            fill=colors["accent"],
            opacity=opacity
        ))

    dwg.add(dwg.text(
        "Академические основы и архитектурная эволюция",
        insert=(width/2, height - 30),
        text_anchor="middle",
        font_size="26px",
        fill=colors["text_secondary"],
        font_family="Arial, sans-serif",
        font_style="italic"
    ))

    # === ФИНАЛЬНАЯ ДИАГНОСТИЧЕСКАЯ НАДПИСЬ ===
    dwg.add(dwg.text(
        "ДИАГНОСТИКА: крест=центр, зелёный=углы, фиолетовый=рамка по краю, бирюзовый=рамка с отступом",
        insert=(width/2, height - 60),
        text_anchor="middle",
        font_size="14px",
        fill="#ff0000",
        font_family="monospace",
        font_weight="bold"
    ))

    return dwg
