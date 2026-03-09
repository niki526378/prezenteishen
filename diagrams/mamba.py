"""
Генерация диаграммы архитектуры Mamba и сравнения сложности с трансформерами
Визуализация: линейная сложность O(N) vs квадратичная O(N²), выборочный механизм состояния
"""
import svgwrite
from .utils import get_theme_colors
import math

def create_mamba_comparison(width: int = 800, height: int = 600,
                           theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """
    Создание диаграммы сравнения сложности и архитектуры Mamba

    Структура:
      Верхняя часть: Графики сложности (линейная vs квадратичная)
      Нижняя часть: Архитектура Mamba с выборочным механизмом состояния
    """
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))

    # Фон
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=colors["background"]))

    # Заголовок
    dwg.add(dwg.text('Mamba: линейная сложность для длинных последовательностей',
                    insert=(width/2, 45),
                    text_anchor="middle",
                    font_size="22px",
                    fill=colors["accent"],
                    font_family="Arial, sans-serif",
                    font_weight="bold"))

    # === ВЕРХНЯЯ ЧАСТЬ: СРАВНЕНИЕ СЛОЖНОСТИ ===
    complexity_y = 90
    graph_width = width * 0.85
    graph_height = 180
    graph_x = (width - graph_width) / 2

    # Заголовок графика
    dwg.add(dwg.text('Сравнение вычислительной сложности',
                    insert=(width/2, complexity_y - 15),
                    text_anchor="middle",
                    font_size="16px",
                    fill=colors["text"],
                    font_family="Arial, sans-serif"))

    # Оси графика
    # Вертикальная ось (время/память)
    dwg.add(dwg.line(
        start=(graph_x, complexity_y + graph_height),
        end=(graph_x, complexity_y),
        stroke=colors["text_secondary"],
        stroke_width=1.5
    ))
    # Горизонтальная ось (длина последовательности)
    dwg.add(dwg.line(
        start=(graph_x, complexity_y + graph_height),
        end=(graph_x + graph_width, complexity_y + graph_height),
        stroke=colors["text_secondary"],
        stroke_width=1.5
    ))

    # Подписи осей
    dwg.add(dwg.text('O(N)',
                    insert=(graph_x - 25, complexity_y + 10),
                    text_anchor="end",
                    font_size="12px",
                    fill=colors["text_secondary"],
                    font_family="Arial, sans-serif"))
    dwg.add(dwg.text('O(N²)',
                    insert=(graph_x - 25, complexity_y + graph_height - 10),
                    text_anchor="end",
                    font_size="12px",
                    fill=colors["text_secondary"],
                    font_family="Arial, sans-serif"))
    dwg.add(dwg.text('Длина последовательности (N)',
                    insert=(graph_x + graph_width/2, complexity_y + graph_height + 30),
                    text_anchor="middle",
                    font_size="13px",
                    fill=colors["text_secondary"],
                    font_family="Arial, sans-serif"))

    # Кривая квадратичной сложности (Трансформер)
    transformer_points = []
    for i in range(20):
        t = i / 19
        x = graph_x + t * graph_width * 0.95
        # Квадратичная кривая с экспоненциальным ускорением
        y = complexity_y + graph_height - (t ** 2) * graph_height * 0.9
        transformer_points.append((x, y))

    dwg.add(dwg.polyline(
        points=transformer_points,
        fill="none",
        stroke="#ff6b6b",  # Красный для трансформера (проблема)
        stroke_width=3,
        stroke_dasharray="0"
    ))

    # Кривая линейной сложности (Mamba)
    mamba_points = []
    for i in range(20):
        t = i / 19
        x = graph_x + t * graph_width * 0.95
        # Линейная кривая
        y = complexity_y + graph_height - t * graph_height * 0.4
        mamba_points.append((x, y))

    dwg.add(dwg.polyline(
        points=mamba_points,
        fill="none",
        stroke=colors["accent"],  # Бирюзовый для Mamba (решение)
        stroke_width=3,
        stroke_dasharray="0"
    ))

    # Точки-маркеры на концах кривых
    dwg.add(dwg.circle(
        center=transformer_points[-1],
        r=6,
        fill="#ff6b6b",
        stroke=colors["background"],
        stroke_width=2
    ))
    dwg.add(dwg.circle(
        center=mamba_points[-1],
        r=6,
        fill=colors["accent"],
        stroke=colors["background"],
        stroke_width=2
    ))

    # Легенда графика
    legend_x = graph_x + graph_width - 180
    legend_y = complexity_y + 25

    # Трансформер
    dwg.add(dwg.line(
        start=(legend_x, legend_y),
        end=(legend_x + 30, legend_y),
        stroke="#ff6b6b",
        stroke_width=3
    ))
    dwg.add(dwg.text('Трансформер: O(N²)',
                    insert=(legend_x + 40, legend_y + 4),
                    text_anchor="start",
                    font_size="13px",
                    fill="#ff6b6b",
                    font_family="Arial, sans-serif",
                    font_weight="bold"))

    # Mamba
    dwg.add(dwg.line(
        start=(legend_x, legend_y + 25),
        end=(legend_x + 30, legend_y + 25),
        stroke=colors["accent"],
        stroke_width=3
    ))
    dwg.add(dwg.text('Mamba: O(N)',
                    insert=(legend_x + 40, legend_y + 29),
                    text_anchor="start",
                    font_size="13px",
                    fill=colors["accent"],
                    font_family="Arial, sans-serif",
                    font_weight="bold"))

    # === НИЖНЯЯ ЧАСТЬ: АРХИТЕКТУРА MAMBA ===
    arch_y = complexity_y + graph_height + 60
    block_width = 140
    block_height = 60
    block_spacing = 25
    start_x = (width - (5 * block_width + 4 * block_spacing)) / 2

    # Заголовок архитектуры
    dwg.add(dwg.text('Архитектура Mamba: выборочный механизм состояния',
                    insert=(width/2, arch_y - 20),
                    text_anchor="middle",
                    font_size="16px",
                    fill=colors["accent"],
                    font_family="Arial, sans-serif",
                    font_weight="bold"))

    # Этап 1: Входная последовательность
    _draw_architecture_block(
        dwg, start_x, arch_y, block_width, block_height,
        "Входная\nпоследовательность",
        colors["secondary"], colors["text"], 14
    )
    _draw_arrow_horizontal(
        dwg,
        (start_x + block_width, arch_y + block_height/2),
        (start_x + block_width + block_spacing, arch_y + block_height/2),
        colors["accent"]
    )

    # Этап 2: Проекция в скрытое пространство
    _draw_architecture_block(
        dwg,
        start_x + block_width + block_spacing, arch_y,
        block_width, block_height,
        "Проекция\nв скрытое пространство",
        colors["secondary"], colors["text"], 13
    )
    _draw_arrow_horizontal(
        dwg,
        (start_x + 2*block_width + block_spacing, arch_y + block_height/2),
        (start_x + 2*block_width + 2*block_spacing, arch_y + block_height/2),
        colors["accent"]
    )

    # Этап 3: ВЫБОРОЧНЫЙ МЕХАНИЗМ СОСТОЯНИЯ (ключевой блок)
    selective_x = start_x + 2*block_width + 2*block_spacing
    _draw_architecture_block(
        dwg,
        selective_x, arch_y,
        block_width + 30, block_height + 20,  # Увеличенный размер для акцента
        "ВЫБОРОЧНЫЙ\nМЕХАНИЗМ\nСОСТОЯНИЯ (SSM)",
        colors["primary"], colors["accent"], 14, bold=True
    )
    _draw_arrow_horizontal(
        dwg,
        (selective_x + block_width + 30, arch_y + block_height/2 + 10),
        (selective_x + block_width + 30 + block_spacing, arch_y + block_height/2 + 10),
        colors["accent"]
    )

    # Этап 4: Выходная проекция
    output_x = selective_x + block_width + 30 + block_spacing
    _draw_architecture_block(
        dwg,
        output_x, arch_y,
        block_width, block_height,
        "Выходная\nпроекция",
        colors["secondary"], colors["text"], 13
    )
    _draw_arrow_horizontal(
        dwg,
        (output_x + block_width, arch_y + block_height/2),
        (output_x + block_width + block_spacing, arch_y + block_height/2),
        colors["accent"]
    )

    # Этап 5: Выходная последовательность
    _draw_architecture_block(
        dwg,
        output_x + block_width + block_spacing, arch_y,
        block_width, block_height,
        "Выходная\nпоследовательность",
        colors["secondary"], colors["text"], 14
    )

    # === ПОДПИСЬ КЛЮЧЕВОГО ПРЕИМУЩЕСТВА ===
    advantage_y = arch_y + block_height + 45
    dwg.add(dwg.rect(
        insert=(width*0.15, advantage_y - 25),
        size=(width*0.7, 60),
        rx=12,
        fill=colors["primary"],
        stroke=colors["accent"],
        stroke_width=2,
        opacity=0.3
    ))

    dwg.add(dwg.text('Ключевое преимущество:',
                    insert=(width/2, advantage_y - 5),
                    text_anchor="middle",
                    font_size="15px",
                    fill=colors["accent"],
                    font_family="Arial, sans-serif",
                    font_weight="bold"))
    dwg.add(dwg.text('Выборочный механизм состояния адаптирует память к контексту,',
                    insert=(width/2, advantage_y + 15),
                    text_anchor="middle",
                    font_size="13px",
                    fill=colors["text"],
                    font_family="Arial, sans-serif"))
    dwg.add(dwg.text('игнорируя нерелевантную информацию → линейная сложность O(N)',
                    insert=(width/2, advantage_y + 33),
                    text_anchor="middle",
                    font_size="13px",
                    fill=colors["text"],
                    font_family="Arial, sans-serif"))

    # === ФОРМУЛА СЛОЖНОСТИ В УГЛУ ===
    formula_x = width - 180
    formula_y = height - 30
    dwg.add(dwg.rect(
        insert=(formula_x - 10, formula_y - 25),
        size=(190, 45),
        rx=8,
        fill=colors["secondary"],
        stroke=colors["accent"],
        stroke_width=1.5
    ))
    dwg.add(dwg.text('Сложность вычислений:',
                    insert=(formula_x + 85, formula_y - 12),
                    text_anchor="middle",
                    font_size="12px",
                    fill=colors["text_secondary"],
                    font_family="Arial, sans-serif"))
    dwg.add(dwg.text('Transformer: O(N²)',
                    insert=(formula_x + 85, formula_y + 5),
                    text_anchor="middle",
                    font_size="14px",
                    fill="#ff6b6b",
                    font_family="Arial, sans-serif",
                    font_weight="bold"))
    dwg.add(dwg.text('Mamba: O(N)',
                    insert=(formula_x + 85, formula_y + 22),
                    text_anchor="middle",
                    font_size="14px",
                    fill=colors["accent"],
                    font_family="Arial, sans-serif",
                    font_weight="bold"))

    return dwg


def _draw_architecture_block(dwg, x, y, width, height, label, fill_color, text_color, font_size, bold=False):
    """Рисование блока архитектуры с закругленными углами"""
    # Основной прямоугольник
    dwg.add(dwg.rect(
        insert=(x, y),
        size=(width, height),
        rx=10,
        fill=fill_color,
        stroke=text_color,
        stroke_width=1.8
    ))

    # Текст по центру (с разбивкой на строки)
    lines = label.split('\n')
    line_height = font_size * 1.4

    for i, line in enumerate(lines):
        dwg.add(dwg.text(
            line,
            insert=(x + width/2, y + height/2 - (len(lines)-1)*line_height/2 + i*line_height + font_size*0.3),
            text_anchor="middle",
            font_size=f"{font_size}px",
            fill=text_color,
            font_family="Arial, sans-serif",
            font_weight="bold" if bold else "normal"
        ))


def _draw_arrow_horizontal(dwg, start, end, color, stroke_width=2.5):
    """Рисование горизонтальной стрелки с треугольным наконечником"""
    # Основная линия
    dwg.add(dwg.line(
        start=start,
        end=(end[0] - 10, end[1]),  # Оставляем место для наконечника
        stroke=color,
        stroke_width=stroke_width,
        fill="none"
    ))

    # Треугольный наконечник
    arrow_size = 10
    tip = end
    left = (end[0] - arrow_size, end[1] - arrow_size/1.5)
    right = (end[0] - arrow_size, end[1] + arrow_size/1.5)

    dwg.add(dwg.polygon(
        points=[tip, left, right],
        fill=color,
        stroke="none"
    ))


def _draw_curved_arrow(dwg, start, end, color, control_offset=40):
    """Рисование изогнутой стрелки для обратных связей"""
    # Кривая Безье
    control_x = (start[0] + end[0]) / 2
    control_y = start[1] - control_offset

    path_data = f"M {start[0]},{start[1]} Q {control_x},{control_y} {end[0]},{end[1]}"
    dwg.add(dwg.path(
        d=path_data,
        fill="none",
        stroke=color,
        stroke_width=2,
        stroke_dasharray="5,3"
    ))

    # Наконечник стрелки (упрощенный)
    dx = end[0] - control_x
    dy = end[1] - control_y
    length = math.hypot(dx, dy)
    if length > 0:
        ux = dx / length
        uy = dy / length
        tip = end
        left = (end[0] - ux * 8 - uy * 5, end[1] - uy * 8 + ux * 5)
        right = (end[0] - ux * 8 + uy * 5, end[1] - uy * 8 - ux * 5)

        dwg.add(dwg.polygon(
            points=[tip, left, right],
            fill=color,
            stroke="none"
        ))
