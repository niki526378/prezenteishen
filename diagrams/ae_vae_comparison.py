"""
Генерация диаграмм сравнения автоэнкодеров — ТОЛЬКО создание объекта, НЕ сохранение!
"""
import svgwrite
import numpy as np
from .utils import get_theme_colors


def create_ae_vae_comparison(width: int = 800, height: int = 600,
                             theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """Создание объекта сравнения архитектуры AE (точка) и VAE (облако) в латентном пространстве"""
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=colors["background"]))

    # Заголовок
    dwg.add(dwg.text('Сравнение: Автоэнкодер vs Вариационный автоэнкодер', insert=(width/2, height*0.10), text_anchor="middle", font_size="22px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Левая колонка: AE
    left_x = width * 0.3
    dwg.add(dwg.text('Автоэнкодер (AE)', insert=(left_x, height*0.22), text_anchor="middle", font_size="19px", fill=colors["primary"], font_family="Arial, sans-serif", font_weight="bold"))

    # Входной слой AE
    dwg.add(dwg.rect(insert=(left_x - 60, height*0.35 - 25), size=(120, 50), rx=10, fill=colors["secondary"], stroke=colors["accent"], stroke_width=1.5))
    dwg.add(dwg.text('Вход', insert=(left_x, height*0.35), text_anchor="middle", font_size="16px", fill=colors["text"], font_family="Arial, sans-serif"))

    # Стрелка вход → энкодер
    dwg.add(dwg.line(start=(left_x, height*0.35 + 25), end=(left_x, height*0.42 - 25), stroke=colors["accent"], stroke_width=2.0))

    # Энкодер AE
    dwg.add(dwg.rect(insert=(left_x - 50, height*0.42 - 20), size=(100, 40), rx=8, fill=colors["primary"], stroke=colors["accent"], stroke_width=2.0))
    dwg.add(dwg.text('Энкодер', insert=(left_x, height*0.42), text_anchor="middle", font_size="15px", fill=colors["accent"], font_family="Arial, sans-serif"))

    # Стрелка энкодер → латентное пространство
    dwg.add(dwg.line(start=(left_x, height*0.42 + 20), end=(left_x, height*0.50 - 25), stroke=colors["accent"], stroke_width=2.0))

    # Латентное пространство AE (точка)
    dwg.add(dwg.circle(center=(left_x, height*0.50), r=18, fill=colors["accent"], stroke=colors["background"], stroke_width=2.0))
    dwg.add(dwg.text('z', insert=(left_x, height*0.50 + 5), text_anchor="middle", font_size="18px", fill=colors["background"], font_family="Arial, sans-serif", font_weight="bold"))
    dwg.add(dwg.text('(точка)', insert=(left_x, height*0.50 + 30), text_anchor="middle", font_size="13px", fill=colors["text_secondary"], font_family="Arial, sans-serif", font_style="italic"))

    # Стрелка латентное → декодер
    dwg.add(dwg.line(start=(left_x, height*0.50 + 25), end=(left_x, height*0.58 - 20), stroke=colors["accent"], stroke_width=2.0))

    # Декодер AE
    dwg.add(dwg.rect(insert=(left_x - 50, height*0.58 - 20), size=(100, 40), rx=8, fill=colors["primary"], stroke=colors["accent"], stroke_width=2.0))
    dwg.add(dwg.text('Декодер', insert=(left_x, height*0.58), text_anchor="middle", font_size="15px", fill=colors["accent"], font_family="Arial, sans-serif"))

    # Стрелка декодер → выход
    dwg.add(dwg.line(start=(left_x, height*0.58 + 20), end=(left_x, height*0.65 - 25), stroke=colors["accent"], stroke_width=2.0))

    # Выходной слой AE
    dwg.add(dwg.rect(insert=(left_x - 60, height*0.65 - 25), size=(120, 50), rx=10, fill=colors["secondary"], stroke=colors["accent"], stroke_width=1.5))
    dwg.add(dwg.text('Выход', insert=(left_x, height*0.65), text_anchor="middle", font_size="16px", fill=colors["text"], font_family="Arial, sans-serif"))

    # Правая колонка: VAE
    right_x = width * 0.7
    dwg.add(dwg.text('Вариационный автоэнкодер (VAE)', insert=(right_x, height*0.22), text_anchor="middle", font_size="19px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Входной слой VAE
    dwg.add(dwg.rect(insert=(right_x - 60, height*0.35 - 25), size=(120, 50), rx=10, fill=colors["secondary"], stroke=colors["accent"], stroke_width=1.5))
    dwg.add(dwg.text('Вход', insert=(right_x, height*0.35), text_anchor="middle", font_size="16px", fill=colors["text"], font_family="Arial, sans-serif"))

    # Стрелка вход → энкодер
    dwg.add(dwg.line(start=(right_x, height*0.35 + 25), end=(right_x, height*0.42 - 25), stroke=colors["accent"], stroke_width=2.0))

    # Энкодер VAE
    dwg.add(dwg.rect(insert=(right_x - 50, height*0.42 - 20), size=(100, 40), rx=8, fill=colors["primary"], stroke=colors["accent"], stroke_width=2.0))
    dwg.add(dwg.text('Энкодер', insert=(right_x, height*0.42), text_anchor="middle", font_size="15px", fill=colors["accent"], font_family="Arial, sans-serif"))

    # Стрелка энкодер → латентное пространство
    dwg.add(dwg.line(start=(right_x, height*0.42 + 20), end=(right_x, height*0.50 - 40), stroke=colors["accent"], stroke_width=2.0))

    # Латентное пространство VAE (облако точек)
    np.random.seed(42)
    for _ in range(35):
        angle = np.random.uniform(0, 2 * np.pi)
        radius = np.random.uniform(0, 28)
        px = right_x + radius * np.cos(angle)
        py = height*0.50 + radius * np.sin(angle)
        dwg.add(dwg.circle(center=(px, py), r=3, fill=colors["accent"], opacity=0.8))

    dwg.add(dwg.ellipse(center=(right_x, height*0.50), r=(35, 30), fill="none", stroke=colors["accent"], stroke_width=2.5, stroke_dasharray="5,3"))
    dwg.add(dwg.text('q(z|x)', insert=(right_x, height*0.50 + 5), text_anchor="middle", font_size="17px", fill=colors["accent"], font_family="Arial, sans-serif", font_style="italic"))
    dwg.add(dwg.text('(распределение)', insert=(right_x, height*0.50 + 35), text_anchor="middle", font_size="13px", fill=colors["text_secondary"], font_family="Arial, sans-serif", font_style="italic"))

    # Стрелка латентное → декодер
    dwg.add(dwg.line(start=(right_x, height*0.50 + 40), end=(right_x, height*0.58 - 20), stroke=colors["accent"], stroke_width=2.0))

    # Декодер VAE
    dwg.add(dwg.rect(insert=(right_x - 50, height*0.58 - 20), size=(100, 40), rx=8, fill=colors["primary"], stroke=colors["accent"], stroke_width=2.0))
    dwg.add(dwg.text('Декодер', insert=(right_x, height*0.58), text_anchor="middle", font_size="15px", fill=colors["accent"], font_family="Arial, sans-serif"))

    # Стрелка декодер → выход
    dwg.add(dwg.line(start=(right_x, height*0.58 + 20), end=(right_x, height*0.65 - 25), stroke=colors["accent"], stroke_width=2.0))

    # Выходной слой VAE
    dwg.add(dwg.rect(insert=(right_x - 60, height*0.65 - 25), size=(120, 50), rx=10, fill=colors["secondary"], stroke=colors["accent"], stroke_width=1.5))
    dwg.add(dwg.text('Выход', insert=(right_x, height*0.65), text_anchor="middle", font_size="16px", fill=colors["text"], font_family="Arial, sans-serif"))

    # Преимущества внизу
    dwg.add(dwg.rect(insert=(width*0.15, height*0.78), size=(width*0.70, 60), rx=12, fill=colors["secondary"], opacity=0.35))
    dwg.add(dwg.text('AE: фиксированный код | VAE: распределение → плавная интерполяция между объектами', insert=(width/2, height*0.82), text_anchor="middle", font_size="16px", fill=colors["accent"], font_family="Arial, sans-serif"))

    return dwg
