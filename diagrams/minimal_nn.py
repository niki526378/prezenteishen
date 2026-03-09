"""
Генерация минималистичной нейросети для финального слайда
Расположение в углу (правый нижний) с элегантным дизайном и частицами
"""
import svgwrite
from .utils import get_theme_colors
import math
import random

def create_minimal_nn_corner(width: int = 800, height: int = 600,
                            theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """
    Создание минималистичной нейросети в углу слайда

    Особенности:
      • Расположение в правом нижнем углу
      • Тонкие линии соединений с градиентной прозрачностью
      • Минималистичные круглые нейроны без заливки (только контур)
      • Частицы-точки, движущиеся по связям (визуальный акцент)
      • Элегантная цветовая палитра с акцентами
    """
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))

    # Фон (прозрачный для наложения на слайд)
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill="none"))

    # Параметры расположения в правом нижнем углу
    corner_margin = 60  # Отступ от краев
    network_width = 220  # Ширина сети
    network_height = 180  # Высота сети
    corner_x = width - network_width - corner_margin
    corner_y = height - network_height - corner_margin

    # === СЛОЙ 1: Входной слой (3 нейрона) ===
    layer1_x = corner_x
    layer1_neurons = 3
    layer1_spacing = network_height / (layer1_neurons + 1)

    layer1_positions = []
    for i in range(layer1_neurons):
        y = corner_y + (i + 1) * layer1_spacing
        layer1_positions.append((layer1_x, y))
        # Минималистичный нейрон: тонкий контур, без заливки
        _draw_neuron_minimal(dwg, layer1_x, y, 8, colors["accent"], 1.2, opacity=0.6)

    # === СЛОЙ 2: Скрытый слой (4 нейрона) ===
    layer2_x = corner_x + network_width * 0.45
    layer2_neurons = 4
    layer2_spacing = network_height / (layer2_neurons + 1)

    layer2_positions = []
    for i in range(layer2_neurons):
        y = corner_y + (i + 1) * layer2_spacing
        layer2_positions.append((layer2_x, y))
        _draw_neuron_minimal(dwg, layer2_x, y, 9, colors["accent"], 1.4, opacity=0.8)

    # === СЛОЙ 3: Выходной слой (2 нейрона) ===
    layer3_x = corner_x + network_width
    layer3_neurons = 2
    layer3_spacing = network_height / (layer3_neurons + 1)

    layer3_positions = []
    for i in range(layer3_neurons):
        y = corner_y + (i + 1) * layer3_spacing
        layer3_positions.append((layer3_x, y))
        _draw_neuron_minimal(dwg, layer3_x, y, 10, colors["accent"], 1.6, opacity=1.0)

    # === СВЯЗИ МЕЖДУ СЛОЯМИ ===
    # Связи входного → скрытого слоя
    for x1, y1 in layer1_positions:
        for x2, y2 in layer2_positions:
            _draw_connection_minimal(dwg, x1, y1, x2, y2, colors["accent"], 0.15)
            # Добавляем частицу на некоторые связи для анимационного эффекта
            if random.random() < 0.3:
                _draw_particle_on_connection(dwg, x1, y1, x2, y2, colors["accent"], 0.7)

    # Связи скрытого → выходного слоя
    for x1, y1 in layer2_positions:
        for x2, y2 in layer3_positions:
            _draw_connection_minimal(dwg, x1, y1, x2, y2, colors["accent"], 0.25)
            if random.random() < 0.4:
                _draw_particle_on_connection(dwg, x1, y1, x2, y2, colors["accent"], 0.85)

    # === ЭЛЕГАНТНАЯ НАДПИСЬ "NN" В ЦЕНТРЕ СЕТИ ===
    nn_center_x = corner_x + network_width * 0.55
    nn_center_y = corner_y + network_height * 0.5

    # Тень для текста (очень легкая)
    dwg.add(dwg.text('NN',
                    insert=(nn_center_x + 1.5, nn_center_y + 1.5),
                    text_anchor="middle",
                    font_size="28px",
                    fill=colors["text_secondary"],
                    font_family="Arial, sans-serif",
                    font_weight="bold",
                    opacity=0.15))

    # Основной текст
    dwg.add(dwg.text('NN',
                    insert=(nn_center_x, nn_center_y),
                    text_anchor="middle",
                    font_size="28px",
                    fill=colors["accent"],
                    font_family="Arial, sans-serif",
                    font_weight="bold"))

    # === ДОПОЛНИТЕЛЬНЫЕ ЧАСТИЦЫ В ФОНЕ СЕТИ ===
    _draw_background_particles(dwg, corner_x, corner_y, network_width, network_height, colors["accent"])

    # === ТОНКАЯ РАМОЧКА ВОКРУГ СЕТИ (ОПЦИОНАЛЬНО) ===
    # Очень легкая рамка для визуального выделения области сети
    dwg.add(dwg.rect(
        insert=(corner_x - 15, corner_y - 15),
        size=(network_width + 30, network_height + 30),
        rx=12,
        fill="none",
        stroke=colors["accent"],
        stroke_width=0.8,
        opacity=0.12
    ))

    return dwg


def _draw_neuron_minimal(dwg, x, y, radius, color, stroke_width, opacity=1.0):
    """Рисование минималистичного нейрона: только контур, без заливки"""
    dwg.add(dwg.circle(
        center=(x, y),
        r=radius,
        fill="none",
        stroke=color,
        stroke_width=stroke_width,
        opacity=opacity
    ))


def _draw_connection_minimal(dwg, x1, y1, x2, y2, color, base_opacity=0.2):
    """
    Рисование минималистичной связи между нейронами
    Градиентная прозрачность для глубины восприятия
    """
    # Используем линию с градиентом прозрачности через несколько сегментов
    segments = 8
    for i in range(segments):
        t1 = i / segments
        t2 = (i + 1) / segments

        seg_x1 = x1 + (x2 - x1) * t1
        seg_y1 = y1 + (y2 - y1) * t1
        seg_x2 = x1 + (x2 - x1) * t2
        seg_y2 = y1 + (y2 - y1) * t2

        # Прозрачность увеличивается к центру связи
        seg_opacity = base_opacity * (0.5 + math.sin(math.pi * (t1 + t2) / 2) * 0.5)

        dwg.add(dwg.line(
            start=(seg_x1, seg_y1),
            end=(seg_x2, seg_y2),
            stroke=color,
            stroke_width=0.9,
            opacity=seg_opacity
        ))


def _draw_particle_on_connection(dwg, x1, y1, x2, y2, color, position=0.6):
    """
    Рисование частицы (точки) на связи для визуального акцента
    Имитирует движение сигнала по нейронной сети
    """
    # Позиция частицы вдоль связи (0.0 = начало, 1.0 = конец)
    particle_x = x1 + (x2 - x1) * position
    particle_y = y1 + (y2 - y1) * position

    # Частица как маленький градиентный круг
    gradient_id = f"particle_grad_{abs(hash(f'{particle_x}{particle_y}')) % 10000}"
    gradient = dwg.defs.add(dwg.radialGradient(id=gradient_id))
    gradient.add_stop_color(offset="0%", color=color, opacity="1.0")
    gradient.add_stop_color(offset="70%", color=color, opacity="0.7")
    gradient.add_stop_color(offset="100%", color=color, opacity="0.0")

    dwg.add(dwg.circle(
        center=(particle_x, particle_y),
        r=3.5,
        fill=f"url(#{gradient_id})",
        stroke="none"
    ))


def _draw_background_particles(dwg, x, y, width, height, color):
    """
    Добавление легких частиц-точек в фон области сети для глубины
    Создает ощущение "космоса" или "поля частиц" вокруг сети
    """
    num_particles = 25
    for i in range(num_particles):
        # Псевдослучайные координаты с хешированием для воспроизводимости
        seed = abs(hash(f"bg_particle_{i}_{x}_{y}")) % 1000000
        px = x + (seed % int(width * 10)) / 10.0
        py = y + ((seed // int(width * 10)) % int(height * 10)) / 10.0

        # Размер и прозрачность зависят от расстояния до центра
        center_x = x + width / 2
        center_y = y + height / 2
        dist = math.hypot(px - center_x, py - center_y)
        max_dist = math.hypot(width/2, height/2)
        size = 1.2 + (1.0 - dist / max_dist) * 1.8
        opacity = 0.15 + (1.0 - dist / max_dist) * 0.35

        dwg.add(dwg.circle(
            center=(px, py),
            r=size,
            fill=color,
            opacity=opacity
        ))
