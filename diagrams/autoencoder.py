"""
Генерация диаграмм автоэнкодеров — ТОЛЬКО создание объекта, НЕ сохранение!
"""
import svgwrite
import numpy as np
from .utils import get_theme_colors


def create_autoencoder_diagram(width: int = 800, height: int = 600,
                               theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """Создание объекта диаграммы архитектуры автоэнкодера"""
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
    dwg.add(dwg.text('Архитектура автоэнкодера', insert=(width/2, height*0.12), text_anchor="middle", font_size="24px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))
    dwg.add(dwg.text('Сжатие → Латентное пространство → Восстановление', insert=(width/2, height*0.17), text_anchor="middle", font_size="16px", fill=colors["text_secondary"], font_family="Arial, sans-serif"))

    # Слои энкодера
    encoder_layers = [(width*0.18, 180, 110), (width*0.33, 140, 90), (width*0.48, 80, 50)]
    decoder_layers = [(width*0.52, 80, 50), (width*0.67, 140, 90), (width*0.82, 180, 110)]

    # Энкодер
    for x, w, h in encoder_layers:
        y = height*0.5 - h/2
        dwg.add(dwg.rect(insert=(x - w/2, y), size=(w, h), rx=10, fill=colors["primary"], stroke=colors["accent"], stroke_width=2.5))
        label = "Вход" if x == encoder_layers[0][0] else ("Латент" if x == encoder_layers[-1][0] else "Скрытый")
        dwg.add(dwg.text(label, insert=(x, y - 25), text_anchor="middle", font_size="18px", fill=colors["text"], font_family="Arial, sans-serif"))

    # Декодер
    for x, w, h in decoder_layers:
        y = height*0.5 - h/2
        dwg.add(dwg.rect(insert=(x - w/2, y), size=(w, h), rx=10, fill=colors["primary"], stroke=colors["accent"], stroke_width=2.5))
        if x != decoder_layers[0][0]:
            label = "Выход" if x == decoder_layers[-1][0] else "Скрытый"
            dwg.add(dwg.text(label, insert=(x, y - 25), text_anchor="middle", font_size="18px", fill=colors["text"], font_family="Arial, sans-serif"))

    # Стрелки
    for i in range(len(encoder_layers) - 1):
        x1, w1, _ = encoder_layers[i]
        x2, w2, _ = encoder_layers[i+1]
        dwg.add(dwg.line(start=(x1 + w1/2, height*0.5), end=(x2 - w2/2, height*0.5), stroke=colors["accent"], stroke_width=2.5, marker_end=f"url(#{marker_id})"))

    for i in range(len(decoder_layers) - 1):
        x1, w1, _ = decoder_layers[i]
        x2, w2, _ = decoder_layers[i+1]
        dwg.add(dwg.line(start=(x1 + w1/2, height*0.5), end=(x2 - w2/2, height*0.5), stroke=colors["accent"], stroke_width=2.5, marker_end=f"url(#{marker_id})"))

    # Направления
    dwg.add(dwg.text('Энкодер', insert=(width*0.33, height*0.85), text_anchor="middle", font_size="20px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))
    dwg.add(dwg.text('Декодер', insert=(width*0.67, height*0.85), text_anchor="middle", font_size="20px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    return dwg


def create_vae_diagram(width: int = 800, height: int = 600,
                       theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """Создание объекта диаграммы вариационного автоэнкодера"""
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
    dwg.add(dwg.text('Вариационный автоэнкодер (VAE)', insert=(width/2, height*0.12), text_anchor="middle", font_size="24px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))
    dwg.add(dwg.text('Вероятностное латентное пространство', insert=(width/2, height*0.17), text_anchor="middle", font_size="16px", fill=colors["text_secondary"], font_family="Arial, sans-serif"))

    # Вход
    dwg.add(dwg.rect(insert=(width*0.10 - 65, height*0.45 - 35), size=(130, 70), rx=12, fill=colors["secondary"], stroke=colors["accent"], stroke_width=2.5))
    dwg.add(dwg.text('Вход', insert=(width*0.10, height*0.45 - 12), text_anchor="middle", font_size="18px", fill=colors["text"], font_family="Arial, sans-serif"))
    dwg.add(dwg.text('x', insert=(width*0.10, height*0.45 + 12), text_anchor="middle", font_size="24px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Энкодер
    dwg.add(dwg.rect(insert=(width*0.25 - 75, height*0.45 - 40), size=(150, 80), rx=14, fill=colors["primary"], stroke=colors["accent"], stroke_width=3.0))
    dwg.add(dwg.text('Энкодер', insert=(width*0.25, height*0.45), text_anchor="middle", font_size="20px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Стрелка вход → энкодер
    dwg.add(dwg.line(start=(width*0.10 + 65, height*0.45), end=(width*0.25 - 75, height*0.45), stroke=colors["accent"], stroke_width=3.0, marker_end=f"url(#{marker_id})"))

    # Латентное пространство (распределение)
    latent_x, latent_y = width*0.50, height*0.45
    np.random.seed(42)
    for i in range(40):
        angle = np.random.uniform(0, 2 * np.pi)
        radius = np.random.uniform(0, 40)
        px = latent_x + radius * np.cos(angle)
        py = latent_y + radius * np.sin(angle)
        dwg.add(dwg.circle(center=(px, py), r=3.5, fill=colors["accent"], opacity=0.75))

    dwg.add(dwg.ellipse(center=(latent_x, latent_y), r=(55, 45), fill="none", stroke=colors["accent"], stroke_width=3.0, stroke_dasharray="6,4"))
    dwg.add(dwg.text('q(z|x)', insert=(latent_x, latent_y - 70), text_anchor="middle", font_size="22px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))
    dwg.add(dwg.text('Латентное', insert=(latent_x, latent_y + 60), text_anchor="middle", font_size="16px", fill=colors["text"], font_family="Arial, sans-serif"))
    dwg.add(dwg.text('распределение', insert=(latent_x, latent_y + 82), text_anchor="middle", font_size="16px", fill=colors["text"], font_family="Arial, sans-serif"))

    # Стрелка энкодер → латентное
    dwg.add(dwg.line(start=(width*0.25 + 75, height*0.45), end=(latent_x - 55, latent_y), stroke=colors["accent"], stroke_width=3.0, marker_end=f"url(#{marker_id})"))

    # Декодер
    dwg.add(dwg.rect(insert=(width*0.75 - 75, height*0.45 - 40), size=(150, 80), rx=14, fill=colors["primary"], stroke=colors["accent"], stroke_width=3.0))
    dwg.add(dwg.text('Декодер', insert=(width*0.75, height*0.45), text_anchor="middle", font_size="20px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Стрелка латентное → декодер
    dwg.add(dwg.line(start=(latent_x + 55, latent_y), end=(width*0.75 - 75, height*0.45), stroke=colors["accent"], stroke_width=3.0, marker_end=f"url(#{marker_id})"))

    # Выход
    dwg.add(dwg.rect(insert=(width*0.90 - 65, height*0.45 - 35), size=(130, 70), rx=12, fill=colors["secondary"], stroke=colors["accent"], stroke_width=2.5))
    dwg.add(dwg.text('Выход', insert=(width*0.90, height*0.45 - 12), text_anchor="middle", font_size="18px", fill=colors["text"], font_family="Arial, sans-serif"))
    dwg.add(dwg.text('x̂', insert=(width*0.90, height*0.45 + 12), text_anchor="middle", font_size="24px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Стрелка декодер → выход
    dwg.add(dwg.line(start=(width*0.75 + 75, height*0.45), end=(width*0.90 - 65, height*0.45), stroke=colors["accent"], stroke_width=3.0, marker_end=f"url(#{marker_id})"))

    # Формула внизу
    dwg.add(dwg.rect(insert=(width*0.15, height*0.78), size=(width*0.70, 60), rx=12, fill=colors["secondary"], opacity=0.35))
    dwg.add(dwg.text('L = 𝔼[log p(x|z)] - KL(q(z|x) || p(z))', insert=(width/2, height*0.825), text_anchor="middle", font_size="20px", fill=colors["accent"], font_family="Arial, sans-serif"))

    return dwg
