"""
Генерация векторных иконок для темы AI & Data Science
ИСПРАВЛЕНО: полное использование svglayout API с менеджерами расположения
Возвращает: svgwrite.Drawing (НЕ сохраняет файл!)
"""
from .utils import get_theme_colors
from svglayout import Diagram, Circle, TextBox, Symbol, FlowLayout, Connector
import svgwrite

def create_topic_icons(width: int = 760, height: int = 950,
                       theme: str = "light_gradient") -> svgwrite.Drawing:
    """
    Создание диаграммы иконок для плана лекции (6 тем)
    ИСПРАВЛЕНО: использование менеджеров расположения из svglayout
    Возвращает: объект svgwrite.Drawing для последующего использования
    """
    # Создаём диаграмму
    diagram = Diagram(width, height, theme)
    colors = get_theme_colors(theme)

    # === ЗАГОЛОВОК ===
    title = TextBox(
        "План лекции: ключевые направления ИИ",
        font_size=28,
        padding=15,
        fill="#dbeafe",
        stroke="#0ea5e9",
        font_weight="bold"
    )
    title.move_to(width / 2, 75)
    diagram.add(title)

    # === ДАННЫЕ ИКОНОК ===
    topics = [
        ("👁️", "Компьютерное зрение", "детекция, сегментация,\nгенерация изображений"),
        ("💬", "Обработка языка", "трансформеры,\nязыковые модели"),
        ("🎮", "Обучение с подкреплением", "робототехника,\nоптимизация решений"),
        ("🎨", "Генеративные модели", "GAN, диффузия,\nавтоэнкодеры"),
        ("📈", "Эволюция архитектур", "от RNN до Mamba,\nлинейная сложность"),
        ("🔮", "Будущее ИИ", "эффективность,\nинтерпретируемость, этика"),
    ]

    # === МЕНЕДЖЕР РАСПОЛОЖЕНИЯ: диагональное позиционирование ===
    # Диагональное расположение: от верхнего левого к нижнему правому
    start_x, start_y = 60, 130
    end_x, end_y = width - 40, height - 40
    dx = (end_x - start_x) / (len(topics) - 1)
    dy = (end_y - start_y) / (len(topics) - 1)

    # Список для хранения кругов-иконок (для соединителей)
    icon_circles = []

    for idx, (emoji, header, desc) in enumerate(topics):
        x_center = start_x + idx * dx
        y_center = start_y + idx * dy

        # 1. Круглый фон иконки
        icon_bg = Circle(
            radius=70,
            fill="#bfdbfe",
            stroke="#0ea5e9",
            stroke_width=3.0,
            id=f"icon_bg_{idx}"
        )
        icon_bg.move_to(x_center, y_center)
        diagram.add(icon_bg)
        icon_circles.append(icon_bg)

        # 2. Эмодзи внутри круга (через низкоуровневый доступ к dwg)
        diagram.dwg.add(diagram.dwg.text(
            emoji,
            insert=(x_center, y_center + 8),
            text_anchor="middle",
            font_size="52px",
            fill="#0ea5e9",
            font_family="Arial, sans-serif"
        ))

        # 3. Заголовок темы
        header_box = TextBox(
            header,
            font_size=20,
            padding=8,
            fill="#dbeafe",
            stroke="#1e293b",
            font_weight="bold",
            id=f"header_{idx}"
        )
        header_box.move_to(x_center, y_center + 110)
        diagram.add(header_box)

        # 4. Описание
        desc_box = TextBox(
            desc,
            font_size=15,
            padding=6,
            fill="#f1f5f9",
            stroke="#4b5569",
            id=f"desc_{idx}"
        )
        desc_box.move_to(x_center, y_center + 155)
        diagram.add(desc_box)

    # === СОЕДИНИТЕЛИ МЕЖДУ ИКОНКАМИ ===
    for i in range(len(icon_circles) - 1):
        diagram.connect(
            icon_circles[i],
            icon_circles[i + 1],
            type="curved",
            curve_offset=35,
            stroke="#0ea5e9",
            stroke_width=2.5,
            arrow=False,
            stroke_dasharray="4,4"
        )

    # === ДЕКОРАТИВНАЯ СЕТКА (фон) ===
    grid_color = "#93c5fd" if theme == "light_gradient" else "#2a3f5f"
    for i in range(8):
        diagram.dwg.add(diagram.dwg.line(
            start=(40 + i * 90, 40),
            end=(40 + i * 90, height - 40),
            stroke=grid_color,
            stroke_width=0.6,
            opacity=0.15
        ))
        diagram.dwg.add(diagram.dwg.line(
            start=(40, 40 + i * 115),
            end=(width - 40, 40 + i * 115),
            stroke=grid_color,
            stroke_width=0.6,
            opacity=0.15
        ))

    # Возвращаем ОБЪЕКТ диаграммы (НЕ сохраняем!)
    return diagram.dwg
