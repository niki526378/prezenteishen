"""
Генерация диаграмм сравнения статики и динамики — ТОЛЬКО создание объекта, НЕ сохранение!
"""
import svgwrite
from .utils import get_theme_colors


def create_comparison_static_dynamic(width: int = 800, height: int = 600,
                                    theme: str = "dark_blue_gradient") -> svgwrite.Drawing:
    """Создание объекта сравнения интеллектуализированных (статика) и интеллектуальных (динамика) систем"""
    colors = get_theme_colors(theme)
    dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))
    dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=colors["background"]))

    # Заголовок
    dwg.add(dwg.text('Два уровня «интеллекта»', insert=(width/2, height*0.12), text_anchor="middle",
                    font_size="26px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Левая колонка: Статика (интеллектуализированная)
    left_x = width * 0.3
    dwg.add(dwg.text('Интеллектуализированная', insert=(left_x, height*0.23), text_anchor="middle",
                    font_size="20px", fill=colors["primary"], font_family="Arial, sans-serif", font_weight="bold"))
    dwg.add(dwg.text('система', insert=(left_x, height*0.28), text_anchor="middle",
                    font_size="20px", fill=colors["primary"], font_family="Arial, sans-serif", font_weight="bold"))

    # Блоки статики
    blocks_y = [height*0.42, height*0.60, height*0.78]
    for i, (label, desc) in enumerate([
        ("Алгоритмы", "Жёсткие правила"),
        ("Логика", "Фиксированные связи"),
        ("Вывод", "Детерминированный")
    ]):
        y = blocks_y[i]
        dwg.add(dwg.rect(
            insert=(left_x - 100, y - 30),
            size=(200, 60),
            rx=12,
            fill=colors["secondary"],
            stroke=colors["text"],
            stroke_width=2.0
        ))
        dwg.add(dwg.text(label, insert=(left_x, y - 8), text_anchor="middle",
                        font_size="18px", fill=colors["text"], font_family="Arial, sans-serif", font_weight="bold"))
        dwg.add(dwg.text(desc, insert=(left_x, y + 14), text_anchor="middle",
                        font_size="14px", fill=colors["text_secondary"], font_family="Arial, sans-serif"))

    # Стрелки между блоками (прямые, без обратной связи)
    for i in range(len(blocks_y) - 1):
        dwg.add(dwg.line(
            start=(left_x, blocks_y[i] + 30),
            end=(left_x, blocks_y[i+1] - 30),
            stroke=colors["text"],
            stroke_width=2.5,
            stroke_dasharray="6,4"
        ))

    # Правая колонка: Динамика (интеллектуальная)
    right_x = width * 0.7
    dwg.add(dwg.text('Интеллектуальная', insert=(right_x, height*0.23), text_anchor="middle",
                    font_size="20px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))
    dwg.add(dwg.text('система', insert=(right_x, height*0.28), text_anchor="middle",
                    font_size="20px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))

    # Блоки динамики
    for i, (label, desc) in enumerate([
        ("Обучение", "Адаптация к данным"),
        ("Моделирование", "Динамические связи"),
        ("Вывод", "Вероятностный")
    ]):
        y = blocks_y[i]
        dwg.add(dwg.rect(
            insert=(right_x - 100, y - 30),
            size=(200, 60),
            rx=12,
            fill=colors["primary"],
            stroke=colors["accent"],
            stroke_width=2.5
        ))
        dwg.add(dwg.text(label, insert=(right_x, y - 8), text_anchor="middle",
                        font_size="18px", fill=colors["accent"], font_family="Arial, sans-serif", font_weight="bold"))
        dwg.add(dwg.text(desc, insert=(right_x, y + 14), text_anchor="middle",
                        font_size="14px", fill=colors["text"], font_family="Arial, sans-serif"))

    # Стрелки между блоками + обратная связь
    for i in range(len(blocks_y) - 1):
        dwg.add(dwg.line(
            start=(right_x, blocks_y[i] + 30),
            end=(right_x, blocks_y[i+1] - 30),
            stroke=colors["accent"],
            stroke_width=3.0
        ))

    # Обратная связь (циклическая)
    dwg.add(dwg.path(
        d=f"M {right_x},{blocks_y[-1] + 30} Q {right_x + 120},{height*0.88} {right_x},{blocks_y[0] - 40}",
        stroke=colors["accent"],
        stroke_width=2.5,
        stroke_dasharray="5,5",
        fill="none"
    ))
    dwg.add(dwg.text('Обратная связь', insert=(right_x + 130, height*0.85), text_anchor="start",
                    font_size="16px", fill=colors["accent"], font_family="Arial, sans-serif", font_style="italic"))

    return dwg
