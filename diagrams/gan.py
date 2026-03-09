"""
Генерация диаграмм GAN и диффузионных моделей — ТОЛЬКО создание объекта, НЕ сохранение!
"""
import svgwrite
import random
from .utils import get_theme_colors


def create_gan_architecture(width: int = 800, height: int = 600,
                            theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """Создание объекта диаграммы архитектуры GAN"""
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
    dwg.add(dwg.text('Архитектура GAN', insert=(width/2, height*0.12), text_anchor="middle", font_size="24px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Генератор
    gen_x, gen_y = width * 0.25, height * 0.45
    dwg.add(dwg.rect(insert=(gen_x - 75, gen_y - 40), size=(150, 80), rx=14, fill=colors["primary"], stroke=colors["accent"], stroke_width=3.0))
    dwg.add(dwg.text('Генератор', insert=(gen_x, gen_y), text_anchor="middle", font_size="20px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Дискриминатор
    disc_x, disc_y = width * 0.75, height * 0.45
    dwg.add(dwg.rect(insert=(disc_x - 75, disc_y - 40), size=(150, 80), rx=14, fill=colors["primary"], stroke=colors["accent"], stroke_width=3.0))
    dwg.add(dwg.text('Дискриминатор', insert=(disc_x, disc_y), text_anchor="middle", font_size="20px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Шумовой вектор
    noise_x, noise_y = width * 0.08, height * 0.45
    dwg.add(dwg.circle(center=(noise_x, noise_y), r=25, fill=colors["secondary"], stroke=colors["accent"], stroke_width=2.0))
    dwg.add(dwg.text('z', insert=(noise_x, noise_y + 5), text_anchor="middle", font_size="24px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Стрелки
    dwg.add(dwg.line(start=(noise_x + 25, noise_y), end=(gen_x - 75, gen_y), stroke=colors["accent"], stroke_width=3.0, marker_end=f"url(#{marker_id})"))
    dwg.add(dwg.line(start=(gen_x + 75, gen_y), end=(disc_x - 75, disc_y), stroke=colors["accent"], stroke_width=3.0, marker_end=f"url(#{marker_id})"))

    # Реальные данные
    real_x, real_y = width * 0.5, height * 0.75
    dwg.add(dwg.rect(insert=(real_x - 55, real_y - 30), size=(110, 60), rx=10, fill=colors["secondary"], stroke=colors["accent"], stroke_width=2.0))
    dwg.add(dwg.text('Реальные', insert=(real_x, real_y - 10), text_anchor="middle", font_size="16px", fill=colors["accent"], font_family="Arial, sans-serif"))
    dwg.add(dwg.text('данные', insert=(real_x, real_y + 12), text_anchor="middle", font_size="16px", fill=colors["accent"], font_family="Arial, sans-serif"))

    dwg.add(dwg.line(start=(real_x, real_y - 30), end=(disc_x, disc_y + 40), stroke=colors["accent"], stroke_width=2.5, stroke_dasharray="5,4", marker_end=f"url(#{marker_id})"))

    # Обратная связь (потери)
    dwg.add(dwg.line(start=(disc_x, disc_y - 40), end=(disc_x, disc_y - 70), stroke=colors["accent"], stroke_width=2.0, stroke_dasharray="4,4"))
    dwg.add(dwg.line(start=(disc_x, disc_y - 70), end=(gen_x, disc_y - 70), stroke=colors["accent"], stroke_width=2.0, stroke_dasharray="4,4"))
    dwg.add(dwg.line(start=(gen_x, disc_y - 70), end=(gen_x, gen_y - 40), stroke=colors["accent"], stroke_width=2.0, stroke_dasharray="4,4"))
    dwg.add(dwg.text('потери', insert=(width * 0.5, disc_y - 85), text_anchor="middle", font_size="16px", fill=colors["accent"], font_family="Arial, sans-serif", font_style="italic"))

    return dwg


def create_diffusion_process(width: int = 800, height: int = 600,
                             theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """Создание объекта диаграммы диффузионного процесса"""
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
    dwg.add(dwg.text('Диффузионные модели', insert=(width/2, height*0.12), text_anchor="middle", font_size="24px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))
    dwg.add(dwg.text('Постепенное добавление и удаление шума', insert=(width/2, height*0.18), text_anchor="middle", font_size="16px", fill=colors["text"], font_family="Arial, sans-serif"))

    # Три этапа
    stages = [("Исходное", 0.2), ("Шум", 0.5), ("Восстановление", 0.8)]
    stage_width = 190
    stage_height = 190
    y_center = height * 0.55

    for i, (label, x_pos) in enumerate(stages):
        x_center = width * x_pos

        # Квадрат для изображения
        dwg.add(dwg.rect(insert=(x_center - stage_width/2, y_center - stage_height/2), size=(stage_width, stage_height), rx=12, fill=colors["secondary"], stroke=colors["accent"], stroke_width=2.5))

        # Содержимое этапа
        if i == 0:  # Исходное
            dwg.add(dwg.circle(center=(x_center, y_center), r=45, fill="none", stroke=colors["accent"], stroke_width=3.5))
        elif i == 1:  # Шум
            for _ in range(45):
                px = x_center - stage_width/2 + random.uniform(25, stage_width - 25)
                py = y_center - stage_height/2 + random.uniform(25, stage_height - 25)
                dwg.add(dwg.circle(center=(px, py), r=random.uniform(1.5, 3.5), fill=colors["accent"], opacity=0.7))
        else:  # Восстановление
            dwg.add(dwg.circle(center=(x_center, y_center), r=45, fill="none", stroke=colors["accent"], stroke_width=2.5, stroke_dasharray="5,3"))
            for _ in range(18):
                px = x_center + random.uniform(-55, 55)
                py = y_center + random.uniform(-55, 55)
                dwg.add(dwg.circle(center=(px, py), r=2.0, fill=colors["accent"], opacity=0.5))

        # Подпись
        dwg.add(dwg.text(label, insert=(x_center, y_center + stage_height/2 + 35), text_anchor="middle", font_size="18px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

        # Стрелки между этапами
        if i < len(stages) - 1:
            next_x = width * stages[i+1][1]
            dwg.add(dwg.line(start=(x_center + stage_width/2 + 12, y_center), end=(next_x - stage_width/2 - 12, y_center), stroke=colors["accent"], stroke_width=3.0, marker_end=f"url(#{marker_id})"))
            if i == 0:
                dwg.add(dwg.text('Добавление шума', insert=((x_center + next_x)/2, y_center - 30), text_anchor="middle", font_size="14px", fill=colors["text"], font_family="Arial, sans-serif"))
            else:
                dwg.add(dwg.text('Обучение обратному процессу', insert=((x_center + next_x)/2, y_center - 30), text_anchor="middle", font_size="14px", fill=colors["text"], font_family="Arial, sans-serif"))

    return dwg
