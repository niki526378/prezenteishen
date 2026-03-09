"""
Генерация сравнительных диаграмм — ТОЛЬКО создание объекта, НЕ сохранение!
"""
import svgwrite
import numpy as np
from .utils import get_theme_colors


def create_comparison_chart(width: int = 800, height: int = 600,
                           theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """Создание объекта сравнительной диаграммы (классификация vs кластеризация)"""
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=colors["background"]))

    # Заголовок
    dwg.add(dwg.text('Классификация vs Кластеризация', insert=(width/2, height*0.12), text_anchor="middle",
                    font_size="26px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Левая колонка: Классификация
    left_x = width * 0.28
    dwg.add(dwg.text('Классификация', insert=(left_x, height*0.25), text_anchor="middle",
                    font_size="22px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))
    dwg.add(dwg.text('(с учителем)', insert=(left_x, height*0.30), text_anchor="middle",
                    font_size="18px", fill=colors["text"], font_family="Arial, sans-serif", font_style="italic"))

    # Ось для графика классификации
    plot_size = 200
    plot_x = left_x - plot_size/2
    plot_y = height * 0.38
    dwg.add(dwg.rect(insert=(plot_x, plot_y), size=(plot_size, plot_size),
                    fill=colors["secondary"], opacity=0.15, stroke=colors["text"], stroke_width=1.5))

    # Точки классов
    np.random.seed(42)
    for i, (cx, cy, color) in enumerate([(plot_x + 65, plot_y + 65, "#ff6b6b"),
                                         (plot_x + 145, plot_y + 65, "#4ecdc4"),
                                         (plot_x + 105, plot_y + 145, "#ffd166")]):
        for _ in range(20):
            x = cx + np.random.normal(0, 13)
            y = cy + np.random.normal(0, 13)
            dwg.add(dwg.circle(center=(x, y), r=6.0, fill=color, stroke=colors["background"],
                              stroke_width=1.0, opacity=0.9))

    # Границы решений
    dwg.add(dwg.line(start=(plot_x + 35, plot_y + 105), end=(plot_x + 175, plot_y + 105),
                    stroke=colors["accent"], stroke_width=2.5, stroke_dasharray="5,3"))
    dwg.add(dwg.line(start=(plot_x + 105, plot_y + 35), end=(plot_x + 105, plot_y + 175),
                    stroke=colors["accent"], stroke_width=2.5, stroke_dasharray="5,3"))

    # Правая колонка: Кластеризация
    right_x = width * 0.72
    dwg.add(dwg.text('Кластеризация', insert=(right_x, height*0.25), text_anchor="middle",
                    font_size="22px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))
    dwg.add(dwg.text('(без учителя)', insert=(right_x, height*0.30), text_anchor="middle",
                    font_size="18px", fill=colors["text"], font_family="Arial, sans-serif", font_style="italic"))

    # Ось для графика кластеризации
    plot_x2 = right_x - plot_size/2
    dwg.add(dwg.rect(insert=(plot_x2, plot_y), size=(plot_size, plot_size),
                    fill=colors["secondary"], opacity=0.15, stroke=colors["text"], stroke_width=1.5))

    # Облака точек
    centers = [(plot_x2 + 75, plot_y + 85), (plot_x2 + 155, plot_y + 125), (plot_x2 + 115, plot_y + 165)]
    for i, (cx, cy) in enumerate(centers):
        color = ["#ff6b6b", "#4ecdc4", "#ffd166"][i]
        for _ in range(28):
            angle = np.random.uniform(0, 2 * np.pi)
            radius = np.random.uniform(0, 40)
            x = cx + radius * np.cos(angle)
            y = cy + radius * np.sin(angle)
            dwg.add(dwg.circle(center=(x, y), r=5.5, fill=color, opacity=0.8))

    # Центроиды кластеров
    for cx, cy in centers:
        dwg.add(dwg.circle(center=(cx, cy), r=11, fill=colors["accent"], stroke=colors["background"], stroke_width=2.5))

    # Легенда внизу
    legend_y = height * 0.88
    dwg.add(dwg.text('◦ Четкие метки классов', insert=(width*0.25, legend_y), text_anchor="start",
                    font_size="16px", fill=colors["text"], font_family="Arial, sans-serif"))
    dwg.add(dwg.text('◦ Границы решений', insert=(width*0.25, legend_y + 32), text_anchor="start",
                    font_size="16px", fill=colors["text"], font_family="Arial, sans-serif"))
    dwg.add(dwg.text('◦ Группировка по сходству', insert=(width*0.75, legend_y), text_anchor="end",
                    font_size="16px", fill=colors["text"], font_family="Arial, sans-serif"))
    dwg.add(dwg.text('◦ Центроиды кластеров', insert=(width*0.75, legend_y + 32), text_anchor="end",
                    font_size="16px", fill=colors["text"], font_family="Arial, sans-serif"))

    return dwg
