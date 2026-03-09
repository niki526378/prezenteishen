"""
Генерация диаграмм трансформеров и сравнения сложности — ТОЛЬКО создание объекта, НЕ сохранение!
"""
import svgwrite
import numpy as np
from .utils import get_theme_colors


def create_transformer_diagram(width: int = 800, height: int = 600,
                               theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """Создание объекта диаграммы архитектуры трансформера"""
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=colors["background"]))

    # Заголовок
    dwg.add(dwg.text('Архитектура Трансформера', insert=(width/2, height*0.15), text_anchor="middle", font_size="24px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Encoder (слева)
    enc_width, enc_height = 180, 240
    enc_x, enc_y = width * 0.25 - enc_width/2, height * 0.55 - enc_height/2

    # Внешний контейнер энкодера
    dwg.add(dwg.rect(insert=(enc_x - 15, enc_y - 35), size=(enc_width + 30, enc_height + 50), rx=12, fill="none", stroke=colors["accent"], stroke_width=2.5, stroke_dasharray="5,3"))
    dwg.add(dwg.text('Encoder', insert=(enc_x + enc_width/2, enc_y - 15), text_anchor="middle", font_size="20px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Слои энкодера (6 слоев)
    layer_height = enc_height / 6
    for i in range(6):
        y = enc_y + i * layer_height
        dwg.add(dwg.rect(insert=(enc_x + 10, y + 5), size=(enc_width - 20, layer_height - 10), rx=6, fill=colors["secondary"], stroke=colors["accent"], stroke_width=1))
        dwg.add(dwg.text(f'Слой {i+1}', insert=(enc_x + enc_width/2, y + layer_height/2 + 2), text_anchor="middle", font_size="13px", fill=colors["text"], font_family="Arial, sans-serif"))
        dwg.add(dwg.circle(center=(enc_x + 25, y + layer_height/2), r=7, fill=colors["accent"], opacity=0.8))

    # Decoder (справа)
    dec_x, dec_y = width * 0.75 - enc_width/2, height * 0.55 - enc_height/2

    # Внешний контейнер декодера
    dwg.add(dwg.rect(insert=(dec_x - 15, dec_y - 35), size=(enc_width + 30, enc_height + 50), rx=12, fill="none", stroke=colors["accent"], stroke_width=2.5, stroke_dasharray="5,3"))
    dwg.add(dwg.text('Decoder', insert=(dec_x + enc_width/2, dec_y - 15), text_anchor="middle", font_size="20px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Слои декодера (6 слоев)
    for i in range(6):
        y = dec_y + i * layer_height
        dwg.add(dwg.rect(insert=(dec_x + 10, y + 5), size=(enc_width - 20, layer_height - 10), rx=6, fill=colors["secondary"], stroke=colors["accent"], stroke_width=1))
        dwg.add(dwg.text(f'Слой {i+1}', insert=(dec_x + enc_width/2, y + layer_height/2 + 2), text_anchor="middle", font_size="13px", fill=colors["text"], font_family="Arial, sans-serif"))
        dwg.add(dwg.circle(center=(dec_x + 25, y + layer_height/2), r=7, fill=colors["accent"], opacity=0.8))

    # Стрелки внимания между энкодером и декодером
    arrow_y = height * 0.35
    dwg.add(dwg.line(start=(enc_x + enc_width, arrow_y), end=(dec_x, arrow_y), stroke=colors["accent"], stroke_width=2.5, stroke_dasharray="4,4"))
    dwg.add(dwg.polygon(points=[(dec_x, arrow_y), (dec_x - 10, arrow_y - 5), (dec_x - 10, arrow_y + 5)], fill=colors["accent"]))
    dwg.add(dwg.text('Multi-Head Attention', insert=(width/2, arrow_y - 20), text_anchor="middle", font_size="14px", fill=colors["text"], font_family="Arial, sans-serif"))

    # Входная последовательность
    dwg.add(dwg.text('Вход: [x₁, x₂, ..., xₙ]', insert=(width/2, height*0.22), text_anchor="middle", font_size="16px", fill=colors["text"], font_family="Arial, sans-serif", font_style="italic"))

    # Выходная последовательность
    dwg.add(dwg.text('Выход: [y₁, y₂, ..., yₘ]', insert=(width/2, height*0.88), text_anchor="middle", font_size="16px", fill=colors["text"], font_family="Arial, sans-serif", font_style="italic"))

    # Формула внимания
    dwg.add(dwg.text('Attention(Q,K,V) = softmax(QKᵀ/√dₖ)V', insert=(width/2, height*0.95), text_anchor="middle", font_size="18px", fill=colors["accent"], font_family="Arial, sans-serif", font_style="italic"))

    return dwg


