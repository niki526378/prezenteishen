"""
Генерация диаграммы диффузионного процесса
Визуализация: исходное изображение → добавление шума → обратный процесс → восстановленное изображение
"""
import svgwrite
from .utils import get_theme_colors
import math

def create_diffusion_process(width: int = 800, height: int = 600,
                            theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """
    Создание диаграммы процесса диффузии

    Структура:
      Верхний ряд: Прямой процесс (x₀ → x₁ → ... → xₜ → x_T)
      Нижний ряд: Обратный процесс (x_T → ... → xₜ → ... → x₀)
      Центр: Математическая формула и пояснения
    """
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))

    # Фон
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=colors["background"]))

    # Заголовок
    dwg.add(dwg.text('Диффузионные модели: процесс шумоподавления',
                    insert=(width/2, 45),
                    text_anchor="middle",
                    font_size="22px",
                    fill=colors["accent"],
                    font_family="Arial, sans-serif",
                    font_weight="bold"))

    # Параметры визуализации
    stages = 5  # Количество этапов визуализации
    stage_width = 120
    stage_spacing = 25
    start_x = (width - (stages * stage_width + (stages - 1) * stage_spacing)) / 2
    forward_y = 110  # Y-координата прямого процесса
    backward_y = 320  # Y-координата обратного процесса

    # === ПРЯМОЙ ПРОЦЕСС: добавление шума (сверху) ===
    dwg.add(dwg.text('Прямой процесс: добавление шума',
                    insert=(width/2, forward_y - 25),
                    text_anchor="middle",
                    font_size="16px",
                    fill=colors["text"],
                    font_family="Arial, sans-serif"))

    # Генерация этапов прямого процесса
    for i in range(stages):
        x_pos = start_x + i * (stage_width + stage_spacing)
        noise_level = i / (stages - 1)  # 0.0 → 1.0

        # Рамка этапа
        dwg.add(dwg.rect(
            insert=(x_pos, forward_y),
            size=(stage_width, stage_width),
            rx=8,
            fill=colors["secondary"],
            stroke=colors["accent"] if i == 0 or i == stages - 1 else colors["text_secondary"],
            stroke_width=2 if i == 0 or i == stages - 1 else 1
        ))

        # Визуализация "изображения" с шумом (градиент + точки шума)
        _draw_image_with_noise(dwg, x_pos + 5, forward_y + 5, stage_width - 10, stage_width - 10, noise_level, colors)

        # Подпись этапа
        label = "x₀" if i == 0 else ("xₜ" if i == stages // 2 else ("x_T" if i == stages - 1 else f"x_{i}"))
        dwg.add(dwg.text(label,
                        insert=(x_pos + stage_width/2, forward_y + stage_width + 20),
                        text_anchor="middle",
                        font_size="15px",
                        fill=colors["accent"] if i == 0 or i == stages - 1 else colors["text"],
                        font_family="Arial, sans-serif"))

        # Стрелки между этапами
        if i < stages - 1:
            arrow_start = (x_pos + stage_width, forward_y + stage_width/2)
            arrow_end = (x_pos + stage_width + stage_spacing, forward_y + stage_width/2)
            _draw_arrow(dwg, arrow_start, arrow_end, colors["accent"], stroke_dasharray="5,3")

    # Подпись под прямым процессом
    dwg.add(dwg.text('q(xₜ|xₜ₋₁) = 𝒩(xₜ; √(1-βₜ)xₜ₋₁, βₜI)',
                    insert=(width/2, forward_y + stage_width + 50),
                    text_anchor="middle",
                    font_size="14px",
                    fill=colors["text_secondary"],
                    font_family="Arial, sans-serif",
                    style="font-style: italic;"))

    # === ОБРАТНЫЙ ПРОЦЕСС: удаление шума (снизу) ===
    dwg.add(dwg.text('Обратный процесс: удаление шума (генерация)',
                    insert=(width/2, backward_y - 25),
                    text_anchor="middle",
                    font_size="16px",
                    fill=colors["accent"],
                    font_family="Arial, sans-serif",
                    font_weight="bold"))

    # Генерация этапов обратного процесса (в обратном порядке)
    for i in range(stages):
        x_pos = start_x + (stages - 1 - i) * (stage_width + stage_spacing)  # Обратный порядок
        noise_level = i / (stages - 1)  # 0.0 → 1.0 (но в обратном процессе уменьшается)

        # Рамка этапа
        dwg.add(dwg.rect(
            insert=(x_pos, backward_y),
            size=(stage_width, stage_width),
            rx=8,
            fill=colors["secondary"],
            stroke=colors["accent"] if i == 0 or i == stages - 1 else colors["text_secondary"],
            stroke_width=2 if i == 0 or i == stages - 1 else 1
        ))

        # Визуализация "изображения" с уменьшающимся шумом
        _draw_image_with_noise(dwg, x_pos + 5, backward_y + 5, stage_width - 10, stage_width - 10, 1.0 - noise_level, colors)

        # Подпись этапа
        label = "x_T" if i == 0 else ("xₜ" if i == stages // 2 else ("x₀" if i == stages - 1 else f"x_{stages-1-i}"))
        dwg.add(dwg.text(label,
                        insert=(x_pos + stage_width/2, backward_y + stage_width + 20),
                        text_anchor="middle",
                        font_size="15px",
                        fill=colors["accent"] if i == 0 or i == stages - 1 else colors["text"],
                        font_family="Arial, sans-serif"))

        # Стрелки между этапами (направлены влево)
        if i < stages - 1:
            next_x = start_x + (stages - 2 - i) * (stage_width + stage_spacing)
            arrow_start = (x_pos, backward_y + stage_width/2)
            arrow_end = (next_x + stage_width, backward_y + stage_width/2)
            _draw_arrow(dwg, arrow_start, arrow_end, colors["accent"], stroke_dasharray="0")

    # Подпись под обратным процессом
    dwg.add(dwg.text('p_θ(xₜ₋₁|xₜ) ≈ 𝒩(xₜ₋₁; μ_θ(xₜ,t), Σ_θ(xₜ,t))',
                    insert=(width/2, backward_y + stage_width + 50),
                    text_anchor="middle",
                    font_size="14px",
                    fill=colors["text_secondary"],
                    font_family="Arial, sans-serif",
                    style="font-style: italic;"))

    # === ЦЕНТРАЛЬНЫЙ БЛОК: связь процессов и формула ===
    center_y = (forward_y + stage_width + backward_y) / 2
    dwg.add(dwg.line(
        start=(width/2 - 30, forward_y + stage_width + 30),
        end=(width/2 - 30, backward_y - 30),
        stroke=colors["accent"],
        stroke_width=2,
        stroke_dasharray="4,4"
    ))
    dwg.add(dwg.text('ε',
                    insert=(width/2 - 45, center_y),
                    text_anchor="middle",
                    font_size="24px",
                    fill=colors["accent"],
                    font_family="Arial, sans-serif",
                    font_weight="bold"))

    # Формула в центре
    formula_y = center_y + 25
    dwg.add(dwg.text('xₜ = √ᾱₜ x₀ + √(1-ᾱₜ) ε',
                    insert=(width/2, formula_y),
                    text_anchor="middle",
                    font_size="18px",
                    fill=colors["accent"],
                    font_family="Arial, sans-serif"))
    dwg.add(dwg.text('где ε ~ 𝒩(0, I)',
                    insert=(width/2, formula_y + 22),
                    text_anchor="middle",
                    font_size="14px",
                    fill=colors["text_secondary"],
                    font_family="Arial, sans-serif"))

    # === ЛЕГЕНДА ===
    legend_y = height - 40
    dwg.add(dwg.rect(
        insert=(width*0.25 - 60, legend_y - 15),
        size=(120, 30),
        rx=6,
        fill=colors["secondary"],
        stroke=colors["accent"],
        stroke_width=1.5
    ))
    _draw_image_with_noise(dwg, width*0.25 - 55, legend_y - 10, 20, 20, 0.0, colors)
    dwg.add(dwg.text('Чистое изображение',
                    insert=(width*0.25 + 10, legend_y + 5),
                    text_anchor="start",
                    font_size="12px",
                    fill=colors["text"],
                    font_family="Arial, sans-serif"))

    dwg.add(dwg.rect(
        insert=(width*0.75 - 60, legend_y - 15),
        size=(120, 30),
        rx=6,
        fill=colors["secondary"],
        stroke=colors["accent"],
        stroke_width=1.5
    ))
    _draw_image_with_noise(dwg, width*0.75 - 55, legend_y - 10, 20, 20, 1.0, colors)
    dwg.add(dwg.text('Полный шум',
                    insert=(width*0.75 + 10, legend_y + 5),
                    text_anchor="start",
                    font_size="12px",
                    fill=colors["text"],
                    font_family="Arial, sans-serif"))

    return dwg


def _draw_image_with_noise(dwg, x, y, width, height, noise_level, colors):
    """
    Визуализация "изображения" с градиентом и шумовыми точками

    noise_level: 0.0 = чистое изображение, 1.0 = полный шум
    """
    # Градиент как основа "изображения" (лицо/объект)
    if noise_level < 0.7:
        # Фон градиента для изображения
        gradient_id = f"grad_{abs(hash(f'{x}{y}{noise_level}')) % 10000}"
        gradient = dwg.defs.add(dwg.linearGradient(id=gradient_id, x1="0%", y1="0%", x2="100%", y2="100%"))
        gradient.add_stop_color(offset="0%", color=colors["primary"], opacity="1")
        gradient.add_stop_color(offset="100%", color=colors["accent"], opacity="0.3")
        dwg.add(dwg.rect(
            insert=(x, y),
            size=(width, height),
            fill=f"url(#{gradient_id})",
            rx=4
        ))

        # Упрощенная визуализация "лица" или объекта
        center_x = x + width / 2
        center_y = y + height / 2
        radius = min(width, height) * 0.3

        # Контур "головы"
        dwg.add(dwg.circle(
            center=(center_x, center_y),
            r=radius,
            fill="none",
            stroke=colors["accent"],
            stroke_width=1.5,
            opacity=0.9 - noise_level * 0.5
        ))

        # "Глаза"
        eye_offset = radius * 0.3
        eye_radius = radius * 0.15
        dwg.add(dwg.circle(
            center=(center_x - eye_offset, center_y - eye_offset * 0.5),
            r=eye_radius,
            fill=colors["accent"],
            opacity=0.8 - noise_level * 0.4
        ))
        dwg.add(dwg.circle(
            center=(center_x + eye_offset, center_y - eye_offset * 0.5),
            r=eye_radius,
            fill=colors["accent"],
            opacity=0.8 - noise_level * 0.4
        ))

        # "Рот"
        mouth_y = center_y + eye_offset
        dwg.add(dwg.ellipse(
            center=(center_x, mouth_y),
            r=(eye_offset * 1.2, eye_radius * 0.8),
            fill="none",
            stroke=colors["accent"],
            stroke_width=1.5,
            opacity=0.7 - noise_level * 0.3
        ))

    # Добавление шумовых точек (увеличиваем количество с ростом noise_level)
    num_dots = int(30 * noise_level)
    dot_size = max(1.0, 3.0 - noise_level * 2.0)

    for i in range(num_dots):
        # Псевдослучайные координаты на основе хеша для воспроизводимости
        seed = abs(hash(f"{x}{y}{i}{noise_level}")) % 1000000
        dot_x = x + (seed % int(width * 10)) / 10.0
        dot_y = y + ((seed // int(width * 10)) % int(height * 10)) / 10.0

        # Цвет точки: от акцентного к белому с увеличением шума
        dot_opacity = 0.3 + noise_level * 0.6
        dot_color = colors["accent"] if noise_level < 0.5 else "#ffffff"

        dwg.add(dwg.circle(
            center=(dot_x, dot_y),
            r=dot_size,
            fill=dot_color,
            opacity=dot_opacity
        ))


def _draw_arrow(dwg, start, end, color, stroke_width=2.0, stroke_dasharray="0"):
    """
    Рисование стрелки с треугольным наконечником

    Параметры:
        start: (x, y) начальная точка
        end: (x, y) конечная точка
        stroke_dasharray: "0" = сплошная, "5,3" = пунктир
    """
    # Основная линия стрелки
    dwg.add(dwg.line(
        start=start,
        end=end,
        stroke=color,
        stroke_width=stroke_width,
        stroke_dasharray=stroke_dasharray,
        fill="none"
    ))

    # Расчет наконечника стрелки
    arrow_size = 8
    dx = end[0] - start[0]
    dy = end[1] - start[1]
    length = math.hypot(dx, dy)

    if length == 0:
        return

    # Нормализованный вектор направления
    ux = dx / length
    uy = dy / length

    # Перпендикулярные векторы для наконечника
    px = -uy * arrow_size
    py = ux * arrow_size

    # Точки наконечника
    tip = end
    left = (end[0] - ux * arrow_size * 1.5 + px * 0.7, end[1] - uy * arrow_size * 1.5 + py * 0.7)
    right = (end[0] - ux * arrow_size * 1.5 - px * 0.7, end[1] - uy * arrow_size * 1.5 - py * 0.7)

    # Треугольный наконечник
    dwg.add(dwg.polygon(
        points=[tip, left, right],
        fill=color,
        stroke="none"
    ))
