"""
Генерация диаграмм обучения с подкреплением — ТОЛЬКО создание объекта, НЕ сохранение!
"""
import svgwrite
import numpy as np
from .utils import get_theme_colors


def create_rl_diagram(width: int = 800, height: int = 600,
                      theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """Создание объекта циклической диаграммы обучения с подкреплением"""
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=colors["background"]))

    # Маркер стрелки для цикла
    defs = dwg.defs
    arrow_marker = dwg.marker(insert=(5, 5), size=(10, 10), orient="auto", markerUnits="strokeWidth")
    arrow_marker.add(dwg.path(d="M 0 0 L 10 5 L 0 10 z", fill=colors["accent"]))
    defs.add(arrow_marker)
    marker_id = arrow_marker.get_id()

    # Заголовок
    dwg.add(dwg.text('Цикл обучения с подкреплением', insert=(width/2, height*0.12), text_anchor="middle", font_size="24px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Центр цикла
    center_x, center_y = width/2, height*0.55
    radius = 180

    # Элементы цикла
    elements = [
        ("Состояние", 0),
        ("Действие", 1.57),
        ("Награда", 3.14),
        ("Следующее состояние", 4.71)
    ]

    element_positions = []
    for label, angle in elements:
        x = center_x + radius * 1.2 * np.cos(angle)
        y = center_y + radius * 1.2 * np.sin(angle)
        element_positions.append((x, y, label))

        # Круглый узел
        dwg.add(dwg.circle(center=(x, y), r=45, fill=colors["primary"], stroke=colors["accent"], stroke_width=2.5))

        # Текст
        if "Следующее" in label:
            dwg.add(dwg.text('Следующее', insert=(x, y - 8), text_anchor="middle", font_size="14px", fill=colors["text"], font_family="Arial, sans-serif"))
            dwg.add(dwg.text('состояние', insert=(x, y + 10), text_anchor="middle", font_size="14px", fill=colors["text"], font_family="Arial, sans-serif"))
        else:
            dwg.add(dwg.text(label, insert=(x, y + 5), text_anchor="middle", font_size="16px", fill=colors["text"], font_family="Arial, sans-serif", font_weight="bold"))

    # Стрелки цикла
    for i in range(len(element_positions)):
        x1, y1, _ = element_positions[i]
        x2, y2, _ = element_positions[(i + 1) % len(element_positions)]
        control_x = center_x + radius * 0.7 * np.cos((i * 1.57 + (i + 1) * 1.57) / 2)
        control_y = center_y + radius * 0.7 * np.sin((i * 1.57 + (i + 1) * 1.57) / 2)
        path = dwg.path(d=f"M {x1},{y1} Q {control_x},{control_y} {x2},{y2}", stroke=colors["accent"], stroke_width=3, fill="none", marker_end=f"url(#{marker_id})")
        dwg.add(path)

    # Центральный элемент: Агент
    dwg.add(dwg.circle(center=(center_x, center_y), r=60, fill=colors["secondary"], stroke=colors["accent"], stroke_width=3))
    dwg.add(dwg.text('Агент', insert=(center_x, center_y), text_anchor="middle", font_size="22px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Стрелки к/от агента
    for x, y, label in element_positions:
        if "Действие" in label:
            dwg.add(dwg.line(start=(center_x, center_y), end=(x, y), stroke=colors["accent"], stroke_width=2, stroke_dasharray="4,4", marker_end=f"url(#{marker_id})"))
        else:
            dwg.add(dwg.line(start=(x, y), end=(center_x, center_y), stroke=colors["accent"], stroke_width=2, stroke_dasharray="4,4", marker_end=f"url(#{marker_id})"))

    # Подпись внизу
    dwg.add(dwg.text('Максимизация кумулятивной награды: Gₜ = Rₜ₊₁ + γRₜ₊₂ + γ²Rₜ₊₃ + ...', insert=(width/2, height*0.92), text_anchor="middle", font_size="16px", fill=colors["text_secondary"], font_family="Arial, sans-serif", font_style="italic"))

    return dwg
