import svgwrite
from .utils import get_theme_colors

def create_system_spectrum(width: int = 800, height: int = 600,
                         theme: str = "light_gradient") -> svgwrite.Drawing:
    """Диаграмма спектра систем от автоматических до интеллектуальных"""
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=colors["background"]))

    # Заголовок
    dwg.add(dwg.text('Спектр систем по степени интеллектуальности',
                    insert=(width/2, height*0.09),
                    text_anchor="middle",
                    font_size="26px",
                    fill=colors["accent"],
                    font_family="Arial, sans-serif",
                    font_weight="bold"))

    # Горизонтальная шкала
    scale_y = height * 0.36
    scale_start = width * 0.10
    scale_end = width * 0.90
    dwg.add(dwg.line(start=(scale_start, scale_y),
                    end=(scale_end, scale_y),
                    stroke=colors["accent"],
                    stroke_width=4.5))

    # Стрелки на концах
    dwg.add(dwg.polygon(points=[(scale_start - 12, scale_y - 10),
                               (scale_start - 12, scale_y + 10),
                               (scale_start - 28, scale_y)],
                       fill=colors["accent"]))
    dwg.add(dwg.polygon(points=[(scale_end + 12, scale_y - 10),
                               (scale_end + 12, scale_y + 10),
                               (scale_end + 28, scale_y)],
                       fill=colors["accent"]))

    # Четыре точки на шкале
    systems = [
        (scale_start + (scale_end - scale_start) * 0.15, "Автоматические", "#64ffda"),
        (scale_start + (scale_end - scale_start) * 0.40, "Автоматизированные", "#4ecdc4"),
        (scale_start + (scale_end - scale_start) * 0.65, "Интеллектуализированные", "#ffd166"),
        (scale_start + (scale_end - scale_start) * 0.90, "Интеллектуальные", "#ff6b6b")
    ]

    for x, label, color in systems:
        # Вертикальная линия
        dwg.add(dwg.line(start=(x, scale_y - 25),
                        end=(x, scale_y + 25),
                        stroke=color,
                        stroke_width=4.0))
        # Круглый маркер
        dwg.add(dwg.circle(center=(x, scale_y),
                          r=18,
                          fill=color,
                          stroke=colors["background"],
                          stroke_width=3.0))
        # Подпись (увеличенный шрифт 20px)
        dwg.add(dwg.text(label,
                        insert=(x, scale_y + 52),
                        text_anchor="middle",
                        font_size="20px",
                        fill=colors["text"],
                        font_family="Arial, sans-serif",
                        font_weight="bold"))

    # Ключевые характеристики под шкалой (увеличенный шрифт 18px)
    features_y = height * 0.60
    dwg.add(dwg.text('Жёсткие алгоритмы',
                    insert=(systems[0][0], features_y),
                    text_anchor="middle",
                    font_size="18px",
                    fill=colors["text_secondary"],
                    font_family="Arial, sans-serif",
                    font_weight="normal"))
    dwg.add(dwg.text('Человек + инструмент',
                    insert=(systems[1][0], features_y),
                    text_anchor="middle",
                    font_size="18px",
                    fill=colors["text_secondary"],
                    font_family="Arial, sans-serif",
                    font_weight="normal"))
    dwg.add(dwg.text('Эвристики + правила',
                    insert=(systems[2][0], features_y),
                    text_anchor="middle",
                    font_size="18px",
                    fill=colors["text_secondary"],
                    font_family="Arial, sans-serif",
                    font_weight="normal"))
    dwg.add(dwg.text('Обучение + адаптация',
                    insert=(systems[3][0], features_y),
                    text_anchor="middle",
                    font_size="18px",
                    fill=colors["text_secondary"],
                    font_family="Arial, sans-serif",
                    font_weight="normal"))

    # Критерий внизу
    dwg.add(dwg.rect(insert=(width*0.10, height*0.73),
                    size=(width*0.80, 65),
                    rx=14,
                    fill=colors["secondary"],
                    opacity=0.35))
    dwg.add(dwg.text('Ключевой критерий интеллектуальности: способность к автономному обучению',
                    insert=(width/2, height*0.79),
                    text_anchor="middle",
                    font_size="19px",
                    fill=colors["accent"],
                    font_family="Arial, sans-serif",
                    font_weight="bold"))
    dwg.add(dwg.text('и адаптации в изменяющейся среде без вмешательства человека',
                    insert=(width/2, height*0.86),
                    text_anchor="middle",
                    font_size="19px",
                    fill=colors["accent"],
                    font_family="Arial, sans-serif",
                    font_weight="normal"))

    return dwg
