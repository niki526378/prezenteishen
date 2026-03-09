"""
Генерация диаграмм KAN — ТОЛЬКО создание объекта, НЕ сохранение!
"""
import svgwrite
import numpy as np
from .utils import get_theme_colors


def create_kan_diagram(width: int = 800, height: int = 600,
                       theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """Создание объекта сравнительной диаграммы MLP vs KAN"""
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=colors["background"]))

    # Заголовок
    dwg.add(dwg.text(
        'Kolmogorov-Arnold Networks (KAN)',
        insert=(width/2, height*0.12),
        text_anchor="middle",
        font_size="24px",
        fill=colors["accent"],
        font_family="Arial, sans-serif",
        font_weight="bold"
    ))
    dwg.add(dwg.text(
        'Альтернатива полносвязным сетям (MLP)',
        insert=(width/2, height*0.17),
        text_anchor="middle",
        font_size="18px",
        fill=colors["text"],
        font_family="Arial, sans-serif"
    ))

    # MLP слева
    mlp_x = width * 0.28
    dwg.add(dwg.text(
        'MLP (Multi-Layer Perceptron)',
        insert=(mlp_x, height*0.28),
        text_anchor="middle",
        font_size="20px",
        fill=colors["primary"],
        font_family="Arial, sans-serif",
        font_weight="bold"
    ))

    # Узлы MLP
    mlp_in_nodes = [(mlp_x - 60, height*0.42), (mlp_x, height*0.42), (mlp_x + 60, height*0.42)]
    mlp_out_nodes = [(mlp_x - 60, height*0.62), (mlp_x, height*0.62), (mlp_x + 60, height*0.62)]

    for x, y in mlp_in_nodes:
        dwg.add(dwg.circle(center=(x, y), r=16, fill=colors["secondary"], stroke=colors["text"], stroke_width=1.5))
        dwg.add(dwg.text('x', insert=(x, y + 5), text_anchor="middle", font_size="16px", fill=colors["text"], font_family="Arial, sans-serif"))

    for x, y in mlp_out_nodes:
        dwg.add(dwg.circle(center=(x, y), r=16, fill=colors["secondary"], stroke=colors["text"], stroke_width=1.5))
        dwg.add(dwg.text('y', insert=(x, y + 5), text_anchor="middle", font_size="16px", fill=colors["text"], font_family="Arial, sans-serif"))

    # Связи MLP
    for i, (x1, y1) in enumerate(mlp_in_nodes):
        for j, (x2, y2) in enumerate(mlp_out_nodes):
            dwg.add(dwg.line(start=(x1, y1 + 16), end=(x2, y2 - 16), stroke=colors["text"], stroke_width=2.0, opacity=0.7))
            if i == 0 and j == 0:
                mid_x = (x1 + x2) / 2
                mid_y = (y1 + y2) / 2
                dwg.add(dwg.text('wᵢⱼ', insert=(mid_x - 15, mid_y - 5), text_anchor="middle", font_size="16px", fill=colors["accent"], font_family="Arial, sans-serif"))

    dwg.add(dwg.text('Линейные веса между узлами', insert=(mlp_x, height*0.75), text_anchor="middle", font_size="16px", fill=colors["text"], font_family="Arial, sans-serif", font_style="italic"))

    # Стрелка "вместо"
    dwg.add(dwg.line(start=(width * 0.42, height * 0.52), end=(width * 0.58, height * 0.52), stroke=colors["accent"], stroke_width=2.5, stroke_dasharray="5,3"))
    dwg.add(dwg.polygon(points=[(width * 0.58, height * 0.52), (width * 0.56, height * 0.50), (width * 0.56, height * 0.54)], fill=colors["accent"]))
    dwg.add(dwg.text('вместо', insert=(width/2, height*0.48), text_anchor="middle", font_size="18px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # KAN справа
    kan_x = width * 0.72
    dwg.add(dwg.text(
        'KAN (Kolmogorov-Arnold Network)',
        insert=(kan_x, height*0.28),
        text_anchor="middle",
        font_size="20px",
        fill=colors["accent"],
        font_family="Arial, sans-serif",
        font_weight="bold"
    ))

    kan_in_nodes = [(kan_x - 60, height*0.42), (kan_x, height*0.42), (kan_x + 60, height*0.42)]
    kan_out_nodes = [(kan_x - 60, height*0.62), (kan_x, height*0.62), (kan_x + 60, height*0.62)]

    for x, y in kan_in_nodes:
        dwg.add(dwg.circle(center=(x, y), r=16, fill=colors["primary"], stroke=colors["accent"], stroke_width=2))
        dwg.add(dwg.text('x', insert=(x, y + 5), text_anchor="middle", font_size="16px", fill=colors["text"], font_family="Arial, sans-serif"))

    for x, y in kan_out_nodes:
        dwg.add(dwg.circle(center=(x, y), r=16, fill=colors["primary"], stroke=colors["accent"], stroke_width=2))
        dwg.add(dwg.text('y', insert=(x, y + 5), text_anchor="middle", font_size="16px", fill=colors["text"], font_family="Arial, sans-serif"))

    # Связи KAN (кривые Безье)
    for i, (x1, y1) in enumerate(kan_in_nodes):
        for j, (x2, y2) in enumerate(kan_out_nodes):
            control_x = (x1 + x2) / 2
            control_y = (y1 + y2) / 2 - 35
            path_data = f"M {x1},{y1+16} Q {control_x},{control_y} {x2},{y2-16}"
            dwg.add(dwg.path(d=path_data, stroke=colors["accent"], stroke_width=3.5, fill="none", opacity=0.9))
            if i == 1 and j == 1:
                dwg.add(dwg.text('φᵢⱼ', insert=(control_x, control_y - 10), text_anchor="middle", font_size="20px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    dwg.add(dwg.text('Обучаемые функции на рёбрах', insert=(kan_x, height*0.75), text_anchor="middle", font_size="16px", fill=colors["text"], font_family="Arial, sans-serif", font_style="italic"))

    # Формула
    dwg.add(dwg.rect(insert=(width*0.15, height*0.83), size=(width*0.7, 55), rx=12, fill=colors["secondary"], opacity=0.35))
    dwg.add(dwg.text('f(x) = Σᵢ φᵢ( Σⱼ φᵢⱼ(xⱼ) )  —  Теорема Колмогорова-Арнольда', insert=(width/2, height*0.865), text_anchor="middle", font_size="18px", fill=colors["accent"], font_family="Arial, sans-serif"))

    return dwg


def create_kan_detailed(width: int = 800, height: int = 600,
                        theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """Создание объекта детальной диаграммы структуры KAN"""
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=colors["background"]))

    # Заголовок
    dwg.add(dwg.text('Структура KAN: обучаемые функции на рёбрах', insert=(width/2, height*0.09), text_anchor="middle", font_size="24px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Входной слой
    input_nodes = [(width * 0.2, height * 0.35), (width * 0.2, height * 0.50), (width * 0.2, height * 0.65)]
    for i, (x, y) in enumerate(input_nodes):
        dwg.add(dwg.circle(center=(x, y), r=20, fill=colors["primary"], stroke=colors["accent"], stroke_width=2.5))
        dwg.add(dwg.text(f'x{i+1}', insert=(x, y + 5), text_anchor="middle", font_size="18px", fill=colors["text"], font_family="Arial, sans-serif", font_weight="bold"))

    # Выходной слой
    output_nodes = [(width * 0.8, height * 0.42), (width * 0.8, height * 0.58)]
    for i, (x, y) in enumerate(output_nodes):
        dwg.add(dwg.circle(center=(x, y), r=22, fill=colors["accent"], stroke=colors["background"], stroke_width=2))
        dwg.add(dwg.text(f'y{i+1}', insert=(x, y + 5), text_anchor="middle", font_size="18px", fill=colors["background"], font_family="Arial, sans-serif", font_weight="bold"))

    # Маркер стрелки
    defs = dwg.defs
    arrow_marker = dwg.marker(insert=(5, 5), size=(10, 10), orient="auto", markerUnits="strokeWidth")
    arrow_marker.add(dwg.path(d="M 0 0 L 10 5 L 0 10 z", fill=colors["accent"]))
    defs.add(arrow_marker)
    marker_id = arrow_marker.get_id()

    # Рёбра с функциями (синусоидальная модуляция)
    np.random.seed(42)
    for i, (x1, y1) in enumerate(input_nodes):
        for j, (x2, y2) in enumerate(output_nodes):
            num_points = 15
            points = []
            for t in np.linspace(0, 1, num_points):
                offset = 25 * np.sin(t * np.pi * 3 + i * 0.5) * (0.3 if j == 0 else -0.3)
                x = x1 + t * (x2 - x1)
                y = y1 + t * (y2 - y1) + offset
                points.append((x, y))

            path_data = f"M {points[0][0]},{points[0][1]}"
            for px, py in points[1:]:
                path_data += f" L {px},{py}"

            dwg.add(dwg.path(d=path_data, stroke=colors["accent"], stroke_width=3.0, fill="none", opacity=0.95, marker_end=f"url(#{marker_id})"))

            mid_point = points[len(points)//2]
            dwg.add(dwg.text(f'φ{i+1}{j+1}', insert=(mid_point[0], mid_point[1] - 15), text_anchor="middle", font_size="16px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Пояснительная панель
    panel_x = width * 0.92
    panel_y_start = height * 0.25
    dwg.add(dwg.rect(insert=(panel_x - 100, panel_y_start - 15), size=(180, 180), rx=10, fill=colors["secondary"], opacity=0.4))
    dwg.add(dwg.text('Ключевые особенности:', insert=(panel_x - 10, panel_y_start), text_anchor="end", font_size="16px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    features = ["• Функции φ на рёбрах", "• Не линейные веса", "• Адаптивная форма", "• Меньше параметров"]
    for idx, feature in enumerate(features):
        dwg.add(dwg.text(feature, insert=(panel_x - 15, panel_y_start + 35 + idx * 30), text_anchor="end", font_size="14px", fill=colors["text"], font_family="Arial, sans-serif"))

    # Формула внизу
    dwg.add(dwg.rect(insert=(width*0.18, height*0.86), size=(width*0.64, 45), rx=10, fill=colors["secondary"], opacity=0.35))
    dwg.add(dwg.text('f(x₁, x₂, x₃) = φ₁(φ₁₁(x₁) + φ₁₂(x₂) + φ₁₃(x₃)) + φ₂(φ₂₁(x₁) + φ₂₂(x₂) + φ₂₃(x₃))', insert=(width/2, height*0.89), text_anchor="middle", font_size="15px", fill=colors["accent"], font_family="Arial, sans-serif"))

    return dwg
