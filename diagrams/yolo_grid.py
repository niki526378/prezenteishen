"""
Генерация диаграмм архитектуры YOLO — ТОЛЬКО создание объекта, НЕ сохранение!
"""
import svgwrite
from .utils import get_theme_colors


def create_yolo_grid(width: int = 800, height: int = 600,
                     theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """Создание объекта сетки YOLO 7×7 с предсказаниями боксов"""
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=colors["background"]))

    # Заголовок
    dwg.add(dwg.text('Архитектура YOLO (You Only Look Once)', insert=(width/2, height*0.09), text_anchor="middle", font_size="24px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))
    dwg.add(dwg.text('Разделение изображения на сетку 7×7', insert=(width/2, height*0.14), text_anchor="middle", font_size="18px", fill=colors["text"], font_family="Arial, sans-serif"))

    # Сетка 7x7
    grid_size = 350
    cell_size = grid_size / 7
    grid_x = width/2 - grid_size/2
    grid_y = height*0.5 - grid_size/2

    # Рисуем сетку
    for i in range(8):
        # Вертикальные линии
        x = grid_x + i * cell_size
        dwg.add(dwg.line(
            start=(x, grid_y),
            end=(x, grid_y + grid_size),
            stroke=colors["text"],
            stroke_width=1.0,
            opacity=0.6
        ))
        # Горизонтальные линии
        y = grid_y + i * cell_size
        dwg.add(dwg.line(
            start=(grid_x, y),
            end=(grid_x + grid_size, y),
            stroke=colors["text"],
            stroke_width=1.0,
            opacity=0.6
        ))

    # Выделенные ячейки с боксами (примеры детектирования)
    highlighted = [
        {"row": 1, "col": 2, "boxes": 2, "label": "Машина"},
        {"row": 4, "col": 5, "boxes": 1, "label": "Человек"},
        {"row": 2, "col": 4, "boxes": 2, "label": "Велосипед"}
    ]

    for item in highlighted:
        cell_x = grid_x + item["col"] * cell_size
        cell_y = grid_y + item["row"] * cell_size

        # Подсветка ячейки
        dwg.add(dwg.rect(
            insert=(cell_x, cell_y),
            size=(cell_size, cell_size),
            fill=colors["accent"],
            opacity=0.2,
            stroke=colors["accent"],
            stroke_width=2.5
        ))

        # Боксы внутри ячейки (два пересекающихся прямоугольника)
        if item["boxes"] >= 1:
            dwg.add(dwg.rect(
                insert=(cell_x + cell_size*0.15, cell_y + cell_size*0.15),
                size=(cell_size*0.7, cell_size*0.5),
                rx=3,
                fill="none",
                stroke="#ff6b6b",
                stroke_width=2.5
            ))
        if item["boxes"] >= 2:
            dwg.add(dwg.rect(
                insert=(cell_x + cell_size*0.25, cell_y + cell_size*0.25),
                size=(cell_size*0.6, cell_size*0.6),
                rx=3,
                fill="none",
                stroke="#4ecdc4",
                stroke_width=2.5,
                stroke_dasharray="4,2"
            ))

        # Метка класса рядом с ячейкой
        dwg.add(dwg.text(
            item["label"],
            insert=(cell_x + cell_size/2, cell_y - 15),
            text_anchor="middle",
            font_size="14px",
            fill=colors["accent"],
            font_family="Arial, sans-serif",
            font_weight="bold"
        ))

    # Легенда
    legend_y = height * 0.85
    dwg.add(dwg.rect(insert=(width*0.15, legend_y - 15), size=(25, 25), rx=4, fill="none", stroke="#ff6b6b", stroke_width=2.5))
    dwg.add(dwg.text('Бокс 1', insert=(width*0.15 + 35, legend_y), text_anchor="start", font_size="14px", fill=colors["text"], font_family="Arial, sans-serif"))

    dwg.add(dwg.rect(insert=(width*0.35, legend_y - 15), size=(25, 25), rx=4, fill="none", stroke="#4ecdc4", stroke_width=2.5, stroke_dasharray="4,2"))
    dwg.add(dwg.text('Бокс 2 (альтернатива)', insert=(width*0.35 + 35, legend_y), text_anchor="start", font_size="14px", fill=colors["text"], font_family="Arial, sans-serif"))

    dwg.add(dwg.rect(insert=(width*0.70, legend_y - 15), size=(25, 25), rx=4, fill=colors["accent"], opacity=0.3, stroke=colors["accent"], stroke_width=2.0))
    dwg.add(dwg.text('Активная ячейка', insert=(width*0.70 + 35, legend_y), text_anchor="start", font_size="14px", fill=colors["text"], font_family="Arial, sans-serif"))

    # Формула потерь внизу
    dwg.add(dwg.rect(insert=(width*0.10, height*0.91), size=(width*0.80, 38), rx=8, fill=colors["secondary"], opacity=0.4))
    dwg.add(dwg.text('Loss = λ_coord Σ(x_i - x̂_i)² + Σ(conf_i - ĉonf_i)² + λ_noobj Σ...', insert=(width/2, height*0.935), text_anchor="middle", font_size="15px", fill=colors["accent"], font_family="Arial, sans-serif"))

    return dwg
