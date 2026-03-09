"""
svglayout/shapes.py - ИСПРАВЛЕННАЯ ВЕРСИЯ
Фигуры для диаграмм с полной поддержкой параметров
"""
import math
from .core import Drawable, Point
import svgwrite

class Rectangle(Drawable):
    """Прямоугольник с закруглёнными углами"""
    def __init__(self, width: float, height: float,
                 fill: str = None, stroke: str = None,
                 stroke_width: float = 2.0, rx: float = 0,
                 **kwargs):
        super().__init__(**kwargs)
        self.width = width
        self.height = height
        self.fill = fill
        self.stroke = stroke
        self.stroke_width = stroke_width
        self.rx = rx

    def draw(self, dwg: svgwrite.Drawing):
        dwg.add(dwg.rect(
            insert=(self.position.x - self.width/2, self.position.y - self.height/2),
            size=(self.width, self.height),
            rx=self.rx,
            fill=self.fill or "none",
            stroke=self.stroke or "currentColor",
            stroke_width=self.stroke_width
        ))

    def get_anchor(self, anchor: str = "center") -> Point:
        anchors = {
            "center": Point(self.position.x, self.position.y),
            "top": Point(self.position.x, self.position.y - self.height/2),
            "bottom": Point(self.position.x, self.position.y + self.height/2),
            "left": Point(self.position.x - self.width/2, self.position.y),
            "right": Point(self.position.x + self.width/2, self.position.y),
            "top_left": Point(self.position.x - self.width/2, self.position.y - self.height/2),
            "top_right": Point(self.position.x + self.width/2, self.position.y - self.height/2),
            "bottom_left": Point(self.position.x - self.width/2, self.position.y + self.height/2),
            "bottom_right": Point(self.position.x + self.width/2, self.position.y + self.height/2),
        }
        return anchors.get(anchor, anchors["center"])



# Исправить класс Circle:
class Circle(Drawable):
    def __init__(self, radius: float, fill: str = None,
                 stroke: str = None, stroke_width: float = 2.0,  # ← ДОБАВИТЬ ПАРАМЕТР
                 **kwargs):
        super().__init__(**kwargs)
        self.radius = radius
        self.fill = fill
        self.stroke = stroke
        self.stroke_width = stroke_width  # ← СОХРАНЯТЬ ЗНАЧЕНИЕ

    def draw(self, dwg: svgwrite.Drawing):
        dwg.add(dwg.circle(
            center=(self.position.x, self.position.y),
            r=self.radius,
            fill=self.fill or "none",
            stroke=self.stroke or "currentColor",
            stroke_width=self.stroke_width  # ← ИСПОЛЬЗОВАТЬ ПРИ РИСОВАНИИ
        ))

    def get_anchor(self, anchor: str = "center") -> Point:
        if anchor == "center":
            return Point(self.position.x, self.position.y)
        # ← math ДОЛЖЕН БЫТЬ ИМПОРТИРОВАН!
        angle_map = {"top": -90, "bottom": 90, "left": 180, "right": 0}
        angle = angle_map.get(anchor, 0)
        rad = math.radians(angle)  # ← math.radians() работает только с импортом!
        return Point(
            self.position.x + self.radius * math.cos(rad),
            self.position.y + self.radius * math.sin(rad)
        )

class Ellipse(Drawable):
    """Эллипс"""
    def __init__(self, rx: float, ry: float, fill: str = None,
                 stroke: str = None, stroke_width: float = 2.0,
                 **kwargs):
        super().__init__(**kwargs)
        self.rx = rx
        self.ry = ry
        self.fill = fill
        self.stroke = stroke
        self.stroke_width = stroke_width

    def draw(self, dwg: svgwrite.Drawing):
        dwg.add(dwg.ellipse(
            center=(self.position.x, self.position.y),
            r=(self.rx, self.ry),
            fill=self.fill or "none",
            stroke=self.stroke or "currentColor",
            stroke_width=self.stroke_width
        ))

    def get_anchor(self, anchor: str = "center") -> Point:
        if anchor == "center":
            return Point(self.position.x, self.position.y)
        angle_map = {
            "top": -90, "bottom": 90, "left": 180, "right": 0,
            "top_left": -135, "top_right": -45,
            "bottom_left": 135, "bottom_right": 45
        }
        angle = angle_map.get(anchor, 0)
        rad = math.radians(angle)
        return Point(
            self.position.x + self.rx * math.cos(rad),
            self.position.y + self.ry * math.sin(rad)
        )

class Triangle(Drawable):
    """Равнобедренный треугольник"""
    def __init__(self, base: float, height: float,
                 fill: str = None, stroke: str = None,
                 stroke_width: float = 2.0,
                 orientation: str = "up", **kwargs):
        super().__init__(**kwargs)
        self.base = base
        self.height = height
        self.fill = fill
        self.stroke = stroke
        self.stroke_width = stroke_width
        self.orientation = orientation

    def draw(self, dwg: svgwrite.Drawing):
        # Точки треугольника в зависимости от ориентации
        if self.orientation == "up":
            points = [
                (self.position.x, self.position.y - self.height/2),
                (self.position.x - self.base/2, self.position.y + self.height/2),
                (self.position.x + self.base/2, self.position.y + self.height/2)
            ]
        elif self.orientation == "down":
            points = [
                (self.position.x, self.position.y + self.height/2),
                (self.position.x - self.base/2, self.position.y - self.height/2),
                (self.position.x + self.base/2, self.position.y - self.height/2)
            ]
        elif self.orientation == "left":
            points = [
                (self.position.x - self.height/2, self.position.y),
                (self.position.x + self.height/2, self.position.y - self.base/2),
                (self.position.x + self.height/2, self.position.y + self.base/2)
            ]
        else:  # right
            points = [
                (self.position.x + self.height/2, self.position.y),
                (self.position.x - self.height/2, self.position.y - self.base/2),
                (self.position.x - self.height/2, self.position.y + self.base/2)
            ]

        dwg.add(dwg.polygon(
            points=points,
            fill=self.fill or "none",
            stroke=self.stroke or "currentColor",
            stroke_width=self.stroke_width
        ))

    def get_anchor(self, anchor: str = "center") -> Point:
        return Point(self.position.x, self.position.y)

class TextBox(Drawable):
    """Текстовый блок с автоматической подгонкой размера (ИСПРАВЛЕНО)"""
    def __init__(self, text: str, font_size: int = 14,
                 fill: str = None, stroke: str = None,
                 stroke_width: float = 1.5, padding: float = 8,
                 font_weight: str = "normal", **kwargs):
        super().__init__(**kwargs)
        self.text = text
        self.font_size = font_size
        self.fill = fill
        self.stroke = stroke
        self.stroke_width = stroke_width
        self.padding = padding
        self.font_weight = font_weight
        self._calculate_size()

    def _calculate_size(self):
        """Примерная оценка размера"""
        lines = self.text.split('\n')
        max_line_len = max(len(line) for line in lines)
        self.width = max_line_len * self.font_size * 0.6 + 2 * self.padding
        self.height = len(lines) * self.font_size * 1.4 + 2 * self.padding

    def draw(self, dwg: svgwrite.Drawing):
        # Фон
        dwg.add(dwg.rect(
            insert=(self.position.x - self.width/2, self.position.y - self.height/2),
            size=(self.width, self.height),
            rx=5,
            fill=self.fill or "none",
            stroke=self.stroke or "currentColor",
            stroke_width=self.stroke_width
        ))
        # Текст
        lines = self.text.split('\n')
        for i, line in enumerate(lines):
            y_offset = (i - len(lines)/2 + 0.5) * self.font_size * 1.4
            dwg.add(dwg.text(
                line,
                insert=(self.position.x, self.position.y + y_offset),
                text_anchor="middle",
                font_size=f"{self.font_size}px",
                fill=self.stroke or "currentColor",
                font_family="Arial, sans-serif",
                font_weight=self.font_weight
            ))

    def get_anchor(self, anchor: str = "center") -> Point:
        anchors = {
            "center": Point(self.position.x, self.position.y),
            "top": Point(self.position.x, self.position.y - self.height/2),
            "bottom": Point(self.position.x, self.position.y + self.height/2),
            "left": Point(self.position.x - self.width/2, self.position.y),
            "right": Point(self.position.x + self.width/2, self.position.y),
        }
        return anchors.get(anchor, anchors["center"])

class Symbol(Circle):
    """Круг с центрированным символом/эмодзи внутри"""
    def __init__(self, radius: float, symbol: str, font_size: int = 48,
                 fill: str = None, stroke: str = None,
                 stroke_width: float = 2.0, **kwargs):
        super().__init__(radius, fill, stroke, stroke_width, **kwargs)
        self.symbol = symbol
        self.symbol_font_size = font_size

    def draw(self, dwg: svgwrite.Drawing):
        # Сначала рисуем круг (родительский класс)
        super().draw(dwg)
        # Затем добавляем символ
        dwg.add(dwg.text(
            self.symbol,
            insert=(self.position.x, self.position.y + self.symbol_font_size * 0.15),
            text_anchor="middle",
            font_size=f"{self.symbol_font_size}px",
            fill=self.stroke or "#0ea5e9",
            font_family="Arial, sans-serif"
        ))
