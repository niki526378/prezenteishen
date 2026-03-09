"""
Генерация диаграмм нейросетей — ТОЛЬКО создание объекта, НЕ сохранение!
"""
import svgwrite
import numpy as np
from .utils import get_theme_colors


def create_neural_network_diagram(width: int = 800, height: int = 600,
                                  theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """
    Создание объекта диаграммы полносвязной нейросети

    Возвращает: svgwrite.Drawing (НЕ сохраняет файл!)
    """
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))

    # Фон
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=colors["background"]))

    # Маркер стрелки
    defs = dwg.defs
    arrow_marker = dwg.marker(insert=(5, 5), size=(10, 10), orient="auto", markerUnits="strokeWidth")
    arrow_marker.add(dwg.path(d="M 0 0 L 10 5 L 0 10 z", fill=colors["accent"]))
    defs.add(arrow_marker)
    marker_id = arrow_marker.get_id()

    # Заголовок
    dwg.add(dwg.text(
        'Нейронная сеть',
        insert=(width/2, height*0.12),
        text_anchor="middle",
        font_size="24px",
        fill=colors["accent"],
        font_family="Arial, sans-serif",
        font_weight="bold"
    ))

    # Архитектура сети
    layers = [8, 10, 8, 6]
    layer_gap = width * 0.7 / (len(layers) - 1)
    neuron_radius = 14
    start_x = width * 0.15

    # Связи
    for layer_idx in range(len(layers) - 1):
        x1 = start_x + layer_idx * layer_gap
        x2 = start_x + (layer_idx + 1) * layer_gap
        for i in range(layers[layer_idx]):
            y1 = height * 0.3 + i * (height * 0.4 / max(layers))
            for j in range(layers[layer_idx + 1]):
                y2 = height * 0.3 + j * (height * 0.4 / max(layers))
                dwg.add(dwg.line(
                    start=(x1 + neuron_radius, y1),
                    end=(x2 - neuron_radius, y2),
                    stroke=colors["secondary"],
                    stroke_width=1.0,
                    opacity=0.6
                ))

    # Нейроны
    for layer_idx, neuron_count in enumerate(layers):
        x = start_x + layer_idx * layer_gap
        for i in range(neuron_count):
            y = height * 0.3 + i * (height * 0.4 / max(layers))
            dwg.add(dwg.circle(
                center=(x, y),
                r=neuron_radius,
                fill=colors["primary"],
                stroke=colors["accent"],
                stroke_width=1.8
            ))

    return dwg


def create_regression_plot(width: int = 800, height: int = 600,
                           theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """
    Создание объекта графика регрессии

    Возвращает: svgwrite.Drawing (НЕ сохраняет файл!)
    """
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))

    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=colors["background"]))

    # Маркер стрелки
    defs = dwg.defs
    arrow_marker = dwg.marker(insert=(5, 5), size=(10, 10), orient="auto", markerUnits="strokeWidth")
    arrow_marker.add(dwg.path(d="M 0 0 L 10 5 L 0 10 z", fill=colors["text"]))
    defs.add(arrow_marker)
    marker_id = arrow_marker.get_id()

    # Параметры графика
    margin = 60
    plot_width = width - 2 * margin
    plot_height = height - 2 * margin

    # Оси
    dwg.add(dwg.line(
        start=(margin, height - margin),
        end=(width - margin + 20, height - margin),
        stroke=colors["text"],
        stroke_width=2,
        marker_end=f"url(#{marker_id})"
    ))
    dwg.add(dwg.line(
        start=(margin, height - margin),
        end=(margin, margin - 20),
        stroke=colors["text"],
        stroke_width=2,
        marker_end=f"url(#{marker_id})"
    ))

    # Метки осей
    dwg.add(dwg.text('x', insert=(width - margin + 35, height - margin + 10), text_anchor="middle", font_size="20px", fill=colors["text"], font_family="Arial, sans-serif", font_weight="bold"))
    dwg.add(dwg.text('y', insert=(margin - 25, margin - 35), text_anchor="middle", font_size="20px", fill=colors["text"], font_family="Arial, sans-serif", font_weight="bold"))

    # Точки данных
    np.random.seed(42)
    for _ in range(35):
        x_norm = np.random.uniform(0.1, 0.9)
        y_norm = 0.3 + 0.6 * x_norm + np.random.normal(0, 0.12)
        x = margin + x_norm * plot_width
        y = height - margin - y_norm * plot_height
        dwg.add(dwg.circle(center=(x, y), r=6, fill=colors["accent"], opacity=0.85))

    # Линия регрессии
    x1 = margin + 0.1 * plot_width
    y1 = height - margin - 0.35 * plot_height
    x2 = margin + 0.9 * plot_width
    y2 = height - margin - 0.85 * plot_height
    dwg.add(dwg.line(start=(x1, y1), end=(x2, y2), stroke=colors["accent"], stroke_width=3.5, stroke_dasharray="5,3"))

    # Подпись
    dwg.add(dwg.text('ŷ = f(x; θ)', insert=(margin + 0.7 * plot_width, height - margin - 0.6 * plot_height), text_anchor="start", font_size="18px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Заголовок
    dwg.add(dwg.text('График регрессии', insert=(width/2, margin - 15), text_anchor="middle", font_size="24px", fill=colors["text"], font_family="Arial, sans-serif", font_weight="bold"))

    return dwg
