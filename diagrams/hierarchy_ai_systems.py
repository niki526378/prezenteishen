################################################################################
### LOCATION: diagrams/hierarchy_ai_systems.py
################################################################################
import svgwrite
from .utils import get_theme_colors  # ✅ ПРАВИЛЬНЫЙ ИМПОРТ (было: from diagrams import get_theme_colors)

def create_hierarchy_ai_systems(width: int = 760, height: int = 950,
                                theme: str = "light_gradient") -> svgwrite.Drawing:
    """
    Вертикальная иерархическая диаграмма ИИ, адаптированная под правую колонку слайда.
    Размеры: ширина=300px, высота=405px → соотношение ~0.74 (соответствует 100×135 мм)
    """
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))

    # === РАМОЧКА ПО КРАЯМ (для отладки) ===
    dwg.add(dwg.rect(
        insert=(0, 0),
        size=(width, height),
        fill=colors["background"],
        stroke="#ff6b6b",      # красная рамка — видно границы
        stroke_width=2,
        stroke_dasharray="4,4"  # пунктир, чтобы не мешала
    ))

    # Заголовок (сверху)
    dwg.add(dwg.text('Иерархия ИИ',
                    insert=(width/2, height*0.08),
                    text_anchor="middle",
                    font_size="18px",
                    fill=colors["accent"],
                    font_family="Arial, sans-serif",
                    font_weight="bold"))

    # === УРОВЕНЬ 1: Искусственный интеллект ===
    level1_y = height * 0.16
    dwg.add(dwg.ellipse(center=(width/2, level1_y), r=(90, 28),
                       fill=colors["primary"],
                       stroke=colors["accent"],
                       stroke_width=2.5))
    dwg.add(dwg.text('Искусственный',
                    insert=(width/2, level1_y - 5),
                    text_anchor="middle",
                    font_size="14px",
                    fill=colors["accent"],
                    font_family="Arial, sans-serif",
                    font_weight="bold"))
    dwg.add(dwg.text('интеллект (ИИ)',
                    insert=(width/2, level1_y + 9),
                    text_anchor="middle",
                    font_size="14px",
                    fill=colors["accent"],
                    font_family="Arial, sans-serif",
                    font_weight="bold"))

    # Стрелка вниз
    arrow_start_y = level1_y + 28
    arrow_end_y = height * 0.24
    dwg.add(dwg.line(start=(width/2, arrow_start_y),
                    end=(width/2, arrow_end_y),
                    stroke=colors["accent"],
                    stroke_width=2.5))
    dwg.add(dwg.polygon(points=[
        (width/2, arrow_end_y),
        (width/2 - 6, arrow_end_y - 9),
        (width/2 + 6, arrow_end_y - 9)
    ], fill=colors["accent"]))

    # === УРОВЕНЬ 2: Интеллектуальные системы ===
    level2_y = height * 0.30
    dwg.add(dwg.rect(insert=(width/2 - 85, level2_y - 20),
                    size=(170, 40),
                    rx=10,
                    fill=colors["secondary"],
                    stroke=colors["accent"],
                    stroke_width=2.5))
    dwg.add(dwg.text('Интеллектуальные системы',
                    insert=(width/2, level2_y + 3),
                    text_anchor="middle",
                    font_size="14px",
                    fill=colors["text"],
                    font_family="Arial, sans-serif",
                    font_weight="bold"))

    # Стрелка к первому подуровню
    arrow2_end_y = height * 0.38
    dwg.add(dwg.line(start=(width/2, level2_y + 20),
                    end=(width/2, arrow2_end_y),
                    stroke=colors["accent"],
                    stroke_width=2.5))
    dwg.add(dwg.polygon(points=[
        (width/2, arrow2_end_y),
        (width/2 - 5, arrow2_end_y - 8),
        (width/2 + 5, arrow2_end_y - 8)
    ], fill=colors["accent"]))

    # === УРОВЕНЬ 3: Три ветви ===
    branches = [
        {
            "y": height * 0.46,
            "title": "Символьные системы",
            "subtitle": "(дедуктивный подход)",
            "items": ["Экспертные системы", "Логическое программирование"]
        },
        {
            "y": height * 0.64,
            "title": "Машинное обучение",
            "subtitle": "(индуктивный подход)",
            "items": ["Нейросети", "Алгоритмы обучения"]
        },
        {
            "y": height * 0.82,
            "title": "Гибридные системы",
            "subtitle": "(комбинированный подход)",
            "items": ["Нейро-символьные", "Мультимодальные"]
        }
    ]

    for i, branch in enumerate(branches):
        y_pos = branch["y"]

        # Заголовок ветви
        dwg.add(dwg.rect(insert=(width/2 - 95, y_pos - 25),
                        size=(190, 50),
                        rx=10,
                        fill=colors["primary"],
                        stroke=colors["accent"],
                        stroke_width=2.0))
        dwg.add(dwg.text(branch["title"],
                        insert=(width/2, y_pos - 8),
                        text_anchor="middle",
                        font_size="14px",
                        fill=colors["accent"],
                        font_family="Arial, sans-serif",
                        font_weight="bold"))
        dwg.add(dwg.text(branch["subtitle"],
                        insert=(width/2, y_pos + 10),
                        text_anchor="middle",
                        font_size="11px",
                        fill=colors["text_secondary"],
                        font_family="Arial, sans-serif",
                        font_style="italic"))

        # Элементы ветви
        item_start_y = y_pos + 45
        for idx, item in enumerate(branch["items"]):
            item_y = item_start_y + idx * 32
            dwg.add(dwg.rect(insert=(width/2 - 80, item_y - 15),
                            size=(160, 30),
                            rx=6,
                            fill=colors["secondary"],
                            stroke=colors["text"],
                            stroke_width=1.5))
            dwg.add(dwg.text(item,
                            insert=(width/2, item_y + 2),
                            text_anchor="middle",
                            font_size="12px",
                            fill=colors["text"],
                            font_family="Arial, sans-serif"))

        # Стрелка к следующей ветви
        if i < len(branches) - 1:
            next_y = branches[i + 1]["y"] - 25
            dwg.add(dwg.line(start=(width/2, y_pos + 80),
                            end=(width/2, next_y),
                            stroke=colors["accent"],
                            stroke_width=2.0,
                            stroke_dasharray="4,3"))

    # Легенда (внизу)
    legend_y = height * 0.95
    dwg.add(dwg.text('Каждый уровень — подмножество вышестоящего',
                    insert=(width/2, legend_y),
                    text_anchor="middle",
                    font_size="10px",
                    fill=colors["text_secondary"],
                    font_family="Arial, sans-serif",
                    font_style="italic"))

    return dwg
