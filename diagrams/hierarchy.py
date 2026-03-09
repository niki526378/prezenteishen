"""
Генерация иерархических диаграмм — ТОЛЬКО создание объекта, НЕ сохранение!
"""
import svgwrite
from .utils import get_theme_colors


def create_hierarchy_diagram(width: int = 800, height: int = 600,
                            theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """Создание объекта древовидной диаграммы классификации интеллектуальных систем"""
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=colors["background"]))

    # Заголовок
    dwg.add(dwg.text('Классификация интеллектуальных систем', insert=(width/2, height*0.1), text_anchor="middle",
                    font_size="26px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Корневой узел
    root_x, root_y = width/2, height*0.22
    node_radius = 40
    dwg.add(dwg.circle(center=(root_x, root_y), r=node_radius, fill=colors["primary"],
                      stroke=colors["accent"], stroke_width=3.0))
    dwg.add(dwg.text('ИИ', insert=(root_x, root_y + 5), text_anchor="middle",
                    font_size="22px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Уровень 1: Слабый / Сильный ИИ
    level1_y = height * 0.42
    level1_nodes = [("Слабый ИИ", width * 0.3), ("Сильный ИИ", width * 0.7)]
    for label, x in level1_nodes:
        # Связь с корнем
        dwg.add(dwg.line(start=(root_x, root_y + node_radius), end=(x, level1_y - node_radius),
                        stroke=colors["accent"], stroke_width=2.5, stroke_dasharray="5,3"))
        # Узел
        dwg.add(dwg.circle(center=(x, level1_y), r=node_radius - 5, fill=colors["secondary"],
                          stroke=colors["accent"], stroke_width=2.5))
        dwg.add(dwg.text(label, insert=(x, level1_y + 5), text_anchor="middle",
                        font_size="18px", fill=colors["text"], font_family="Arial, sans-serif"))

    # Уровень 2: Узкий / Общий ИИ (под Слабым ИИ)
    level2_y = height * 0.65
    level2_nodes = [("Узкий ИИ", width * 0.22), ("Общий ИИ", width * 0.38)]
    weak_ai_x = level1_nodes[0][1]
    for label, x in level2_nodes:
        dwg.add(dwg.line(start=(weak_ai_x, level1_y + node_radius - 5), end=(x, level2_y - node_radius + 5),
                        stroke=colors["accent"], stroke_width=2.0, stroke_dasharray="4,4"))
        dwg.add(dwg.rect(insert=(x - 60, level2_y - 30), size=(120, 60), rx=14,
                        fill=colors["primary"], stroke=colors["accent"], stroke_width=2.0))
        dwg.add(dwg.text(label, insert=(x, level2_y - 8), text_anchor="middle",
                        font_size="16px", fill=colors["accent"], font_family="Arial, sans-serif"))
        dwg.add(dwg.text('(ANI)', insert=(x, level2_y + 15), text_anchor="middle",
                        font_size="14px", fill=colors["text"], font_family="Arial, sans-serif"))

    # Уровень 2: Сознательный ИИ (под Сильным ИИ)
    strong_ai_x = level1_nodes[1][1]
    dwg.add(dwg.line(start=(strong_ai_x, level1_y + node_radius - 5), end=(strong_ai_x, level2_y - node_radius + 5),
                    stroke=colors["accent"], stroke_width=2.0, stroke_dasharray="4,4"))
    dwg.add(dwg.rect(insert=(strong_ai_x - 70, level2_y - 30), size=(140, 60), rx=14,
                    fill=colors["primary"], stroke=colors["accent"], stroke_width=2.0))
    dwg.add(dwg.text('Сознательный', insert=(strong_ai_x, level2_y - 8), text_anchor="middle",
                    font_size="16px", fill=colors["accent"], font_family="Arial, sans-serif"))
    dwg.add(dwg.text('(ASI)', insert=(strong_ai_x, level2_y + 15), text_anchor="middle",
                    font_size="14px", fill=colors["text"], font_family="Arial, sans-serif"))

    # Уровень 3: Применения (под Узким ИИ)
    level3_y = height * 0.88
    applications = [("Робототехника", width * 0.15), ("Анализ данных", width * 0.28),
                   ("Генерация контента", width * 0.41)]
    narrow_ai_x = level2_nodes[0][1]
    for label, x in applications:
        dwg.add(dwg.line(start=(narrow_ai_x, level2_y + 30), end=(x, level3_y - 40),
                        stroke=colors["accent"], stroke_width=1.8, stroke_dasharray="3,5"))
        dwg.add(dwg.rect(insert=(x - 50, level3_y - 40), size=(100, 80), rx=12,
                        fill=colors["secondary"], stroke=colors["accent"], stroke_width=2.0))
        dwg.add(dwg.text(label, insert=(x, level3_y), text_anchor="middle",
                        font_size="15px", fill=colors["text"], font_family="Arial, sans-serif"))

    # Легенда
    legend_y = height * 0.96
    dwg.add(dwg.circle(center=(width*0.22, legend_y), r=11, fill=colors["primary"],
                      stroke=colors["accent"], stroke_width=2.0))
    dwg.add(dwg.text('Тип ИИ', insert=(width*0.28, legend_y + 5), text_anchor="start",
                    font_size="14px", fill=colors["text"], font_family="Arial, sans-serif"))
    dwg.add(dwg.rect(insert=(width*0.42, legend_y - 14), size=(26, 26), rx=8,
                    fill=colors["secondary"], stroke=colors["accent"], stroke_width=2.0))
    dwg.add(dwg.text('Применение', insert=(width*0.52, legend_y + 5), text_anchor="start",
                    font_size="14px", fill=colors["text"], font_family="Arial, sans-serif"))

    return dwg
