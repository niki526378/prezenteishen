"""
svglayout — библиотека для создания связанных диаграмм
ИСПРАВЛЕНО: убран дублирующийся импорт TextBox
"""
# Базовые классы
from .core import (
    Diagram,
    Drawable,
    Point,
    Connector,
)

# Фигуры (ИСПРАВЛЕНО: убран дублирующийся TextBox)
from .shapes import (
    Rectangle,
    Circle,
    Ellipse,
    Triangle,
    TextBox,      # ← Теперь только из shapes.py
    Symbol,
)

# Менеджеры расположения
from .layout import (
    GridLayout,
    FlowLayout,
    TreeLayout,
)

# Версия библиотеки
__version__ = "0.1.1"

# Публичный API
__all__ = [
    # Базовые классы
    "Diagram",
    "Drawable",
    "Point",
    "Connector",
    # Фигуры
    "Rectangle",
    "Circle",
    "Ellipse",
    "Triangle",
    "TextBox",
    "Symbol",
    # Менеджеры расположения
    "GridLayout",
    "FlowLayout",
    "TreeLayout",
]

def quick_diagram(width=800, height=600, theme="light_gradient"):
    """Создание диаграммы одной строкой"""
    return Diagram(width, height, theme)
