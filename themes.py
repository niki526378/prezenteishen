# themes.py
"""
ЦЕНТРАЛИЗОВАННЫЕ ЦВЕТОВЫЕ СХЕМЫ
Все темы проекта в одном месте
"""

THEMES = {
    # ══════════════════════════════════════════════════════════════════════════════
    # ТЕМНАЯ ТЕМА (по умолчанию)
    # ══════════════════════════════════════════════════════════════════════════════
    "dark_blue": {
        # Фон и базовые цвета
        "bg": "#0a192f",
        "title": "#64ffda",
        "text": "#ffffff",
        "text_secondary": "#d1d5db",
        "accent": "#64ffda",

        # Фоны блоков
        "subtle_bg": "#112240",
        "primary": "#172a45",
        "secondary": "#2a3f5f",

        # Таблицы
        "table_header": "#172a45",
        "table_cell": "#0f1a28",

        # Формулы
        "formula_bg": "#172a45",

        # Диаграммы (для инлайн блоков)
        "diagram_bg": "#0a192f"
    },

    # ══════════════════════════════════════════════════════════════════════════════
    # СВЕТЛАЯ ТЕМА
    # ══════════════════════════════════════════════════════════════════════════════
    "light": {
        # Фон и базовые цвета
        "bg": "#ffffff",
        "title": "#1e3a8a",
        "text": "#1e293b",
        "text_secondary": "#475569",
        "accent": "#fea5f9",

        # Фоны блоков
        "subtle_bg": "#f8fafc",
        "primary": "#dbeafe",
        "secondary": "#bfdbfe",

        # Таблицы
        "table_header": "#dbeafe",
        "table_cell": "#f1f5f9",

        # Формулы
        "formula_bg": "#dbeafe",

        # Диаграммы (для инлайн блоков)
        "diagram_bg": "#ffffff"
    }
}

# Цветовые схемы для диаграмм (передаются в модуль диаграмм)
DIAGRAM_THEMES = {
    "dark_blue_gradient": {
        "primary": "#172a45",
        "secondary": "#2a3f5f",
        "accent": "#64ffda",
        "background": "#0a192f",
        "text": "#e6f1ff",
        "text_secondary": "#a0aec0",
        "gradient_start": "#0a192f",
        "gradient_end": "#172a45"
    },
   "light_gradient": {
        "primary": "#bfdbfe",        # ← Было #dbeafe (слишком светлое)
        "secondary": "#93c5fd",      # ← Было #bfdbfe
        "accent": "#0ea5e9",
        "background": "#ffffff",
        "text": "#1e293b",
        "text_secondary": "#475569",
        "gradient_start": "#f1f5f9", # ← Было #f8fafc
        "gradient_end": "#bfdbfe"    # ← Было #dbeafe
}
}

def get_theme(theme_name: str = "dark_blue"):
    """Получение цветовой схемы по имени темы"""
    return THEMES.get(theme_name, THEMES["dark_blue"])

def get_diagram_theme(theme_name: str = "dark_blue"):
    """Получение цветовой схемы для диаграмм по имени темы"""
    mapping = {
        "dark_blue": "dark_blue_gradient",
        "light": "light_gradient"
    }
    diagram_theme = mapping.get(theme_name, "dark_blue_gradient")
    return DIAGRAM_THEMES[diagram_theme]


