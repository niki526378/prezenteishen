################################################################################
### LOCATION: diagrams/timeline.py
################################################################################
"""
Генерация временных шкал — ТОЛЬКО создание объекта, НЕ сохранение!
УЛУЧШЕНО: чередование подписей сверху/снизу, лесенка для характеристик, увеличенный шрифт
"""
import svgwrite
from .utils import get_theme_colors

def create_timeline_diagram(width: int = 800, height: int = 600,
                            theme: str = "light_gradient") -> svgwrite.Drawing:
    """Создание объекта хронологической ленты развития архитектур ИИ с чередованием подписей"""
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=colors["background"]))

    # Заголовок (увеличенный шрифт)
    dwg.add(dwg.text('Эволюция архитектур нейросетей',
                    insert=(width/2, height*0.08),
                    text_anchor="middle",
                    font_size="30px",  # ← Увеличен с 28px
                    fill=colors["accent"],
                    font_family="Arial, sans-serif",
                    font_weight="bold"))

    # Горизонтальная линия времени
    timeline_y = height * 0.38  # ← Поднят выше для лучшего баланса
    dwg.add(dwg.line(
        start=(width*0.08, timeline_y),
        end=(width*0.92, timeline_y),
        stroke=colors["accent"],
        stroke_width=4.5  # ← Утолщена для акцента
    ))

    # Точки на временной шкале с ЧЕРЕДОВАНИЕМ подписей (сверху-низ-сверху-низ-сверху)
    eras = [
        ("1943", "Перцептрон", width*0.15, "top"),      # НАД линией
        ("1986", "Backprop", width*0.30, "bottom"),     # ПОД линией
        ("1997", "LSTM", width*0.48, "top"),            # НАД линией
        ("2017", "Transformer", width*0.68, "bottom"),  # ПОД линией
        ("2023", "Mamba", width*0.85, "top")            # НАД линией
    ]

    for year, label, x, position in eras:
        # Вертикальная линия к точке
        line_start_y = timeline_y - 45 if position == "top" else timeline_y + 45
        dwg.add(dwg.line(
            start=(x, timeline_y),
            end=(x, line_start_y),
            stroke=colors["accent"],
            stroke_width=3.5
        ))

        # Круглая точка (увеличенная)
        dwg.add(dwg.circle(
            center=(x, timeline_y),
            r=18,  # ← Увеличен с 16
            fill=colors["primary"],
            stroke=colors["accent"],
            stroke_width=3.5
        ))

        # Позиция текста в зависимости от чередования
        text_y = timeline_y - 65 if position == "top" else timeline_y + 65

        # Год (крупнее)
        dwg.add(dwg.text(
            year,
            insert=(x, text_y - 15),
            text_anchor="middle",
            font_size="22px",  # ← Увеличен с 20px
            fill=colors["text"],
            font_family="Arial, sans-serif",
            font_weight="bold"
        ))

        # Название архитектуры (крупнее и акцентнее)
        dwg.add(dwg.text(
            label,
            insert=(x, text_y + 18),
            text_anchor="middle",
            font_size="24px",  # ← Увеличен с 22px
            fill=colors["accent"],
            font_family="Arial, sans-serif",
            font_weight="bold"
        ))

    # Стрелка направления времени (улучшена)
    dwg.add(dwg.polygon(
        points=[(width*0.92 + 18, timeline_y - 14),
                (width*0.92 + 36, timeline_y),
                (width*0.92 + 18, timeline_y + 14)],
        fill=colors["accent"]
    ))
    dwg.add(dwg.text(
        'Время →',
        insert=(width*0.96, timeline_y - 40),
        text_anchor="middle",
        font_size="20px",  # ← Увеличен с 18px
        fill=colors["text_secondary"],
        font_family="Arial, sans-serif",
        font_style="italic"
    ))

    # Ключевые особенности (ЛЕСЕНКА для избежания пересечений + увеличенный шрифт)
    features = [
        ("Линейная разделимость", "ограничение", width*0.15, -1),   # Сдвинуть влево
        ("Обучение скрытых слоёв", "алгоритм", width*0.30, 1),       # Сдвинуть вправо
        ("Долгосрочная память", "вентили", width*0.48, -1),          # Сдвинуть влево
        ("Параллелизм", "само-внимание", width*0.68, 1),             # Сдвинуть вправо
        ("Линейная сложность", "выборочное состояние", width*0.85, -1) # Сдвинуть влево
    ]
    feature_y_base = height * 0.72

    for title, desc, x, offset_dir in features:
        # Смещение по горизонтали для лесенки
        offset_x = offset_dir * 35

        dwg.add(dwg.rect(
            insert=(x + offset_x - 75, feature_y_base - 32),
            size=(150, 70),  # ← Увеличена высота для двух строк
            rx=14,
            fill=colors["secondary"],
            opacity=0.65
        ))
        dwg.add(dwg.text(
            title,
            insert=(x + offset_x, feature_y_base - 12),
            text_anchor="middle",
            font_size="20px",  # ← Увеличен с 18px
            fill=colors["accent"],
            font_family="Arial, sans-serif",
            font_weight="bold"
        ))
        dwg.add(dwg.text(
            desc,
            insert=(x + offset_x, feature_y_base + 16),
            text_anchor="middle",
            font_size="18px",  # ← Увеличен с 16px
            fill=colors["text"],
            font_family="Arial, sans-serif",
            font_weight="normal"
        ))

    return dwg
