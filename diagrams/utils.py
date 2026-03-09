"""
Утилиты для генератора диаграмм
Поддержка кастомных выходных директорий через параметр output_dir
"""
from pathlib import Path
from typing import Dict

THEME_COLORS = {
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
        "primary": "#dbeafe",
        "secondary": "#bfdbfe",
        "accent": "#0ea5e9",
        "background": "#ffffff",
        "text": "#1e293b",
        "text_secondary": "#475569",
        "gradient_start": "#f8fafc",
        "gradient_end": "#dbeafe"
    }
}
from themes import DIAGRAM_THEMES

# Удаляем локальное определение THEME_COLORS

def get_theme_colors(theme: str = "dark_blue_gradient") -> Dict:
    """Получение цветовой схемы для темы"""
    return DIAGRAM_THEMES.get(theme, DIAGRAM_THEMES["dark_blue_gradient"])


def clear_old_diagrams(output_dir: str = "output/diagrams") -> int:
    """
    Безопасная очистка ТОЛЬКО .svg файлов в указанной директории

    НИКОГДА не трогает:
      - Каталог diagrams/ с исходными .py файлами
      - Другие типы файлов (.png, .json)
    """
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    svg_count = 0
    for svg_file in output_path.glob("*.svg"):
        try:
            svg_file.unlink()
            svg_count += 1
        except Exception as e:
            print(f"⚠️ Ошибка удаления {svg_file.name}: {e}")

    if svg_count > 0:
        print(f"🧹 Удалено {svg_count} старых SVG файлов из {output_dir}/")

    return svg_count
