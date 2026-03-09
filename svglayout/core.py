"""
Базовые классы библиотеки svglayout — всё в одном файле для простоты
"""
import svgwrite
import math
from typing import Optional, List, Dict
from dataclasses import dataclass
import builtins

@dataclass
class Point:
    """Точка с координатами"""
    x: float
    y: float
    id: Optional[str] = None

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y)

    def distance(self, other):
        return math.hypot(self.x - other.x, self.y - other.y)


class Drawable:
    """Базовый класс для всех элементов диаграммы"""
    def __init__(self, id: Optional[str] = None):
        self.id = id or f"obj_{builtins.id(self)}"
        self.position = Point(0, 0)
        self.connections: List['Connector'] = []

    def move_to(self, x: float, y: float):
        """Переместить элемент в заданную точку"""
        self.position = Point(x, y)
        self._update_connections()
        return self

    def offset(self, dx: float, dy: float):
        """Сместить элемент относительно текущей позиции"""
        self.position.x += dx
        self.position.y += dy
        self._update_connections()
        return self

    def _update_connections(self):
        """Обновить все соединения при перемещении"""
        for conn in self.connections:
            conn.update()

    def draw(self, dwg: svgwrite.Drawing):
        raise NotImplementedError

    def get_anchor(self, anchor: str = "center") -> Point:
        raise NotImplementedError


class Diagram:
    """Контейнер для диаграммы"""
    def __init__(self, width: int = 800, height: int = 600, theme: str = "light_gradient"):
        self.width = width
        self.height = height
        self.elements: List[Drawable] = []
        self.connectors: List['Connector'] = []
        self.theme = self._get_theme(theme)
        self.dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))

    def _get_theme(self, theme_name: str) -> Dict:
        themes = {
            "dark_blue_gradient": {
                "bg": "#0a192f", "text": "#e6f1ff", "accent": "#64ffda",
                "primary": "#172a45", "secondary": "#2a3f5f"
            },
            "light_gradient": {
                "bg": "#ffffff", "text": "#1e293b", "accent": "#0ea5e9",
                "primary": "#dbeafe", "secondary": "#bfdbfe"
            }
        }
        return themes.get(theme_name, themes["light_gradient"])

    def add(self, element: Drawable) -> Drawable:
        self.elements.append(element)
        return element

    def connect(self, from_obj: Drawable, to_obj: Drawable,
                type: str = "straight", **kwargs) -> 'Connector':
        connector = Connector(from_obj, to_obj, type, **kwargs)
        self.connectors.append(connector)
        from_obj.connections.append(connector)
        to_obj.connections.append(connector)
        return connector

    def render(self) -> svgwrite.Drawing:
        # Фон
        self.dwg.add(self.dwg.rect(insert=(0, 0), size=(self.width, self.height),
                                   fill=self.theme["bg"]))

        # Соединители сначала (чтобы были под элементами)
        for conn in self.connectors:
            conn.draw(self.dwg)

        # Элементы
        for elem in self.elements:
            elem.draw(self.dwg)

        return self.dwg

    def save(self, filename: str):
        self.render().saveas(filename)


class Connector:
    """Соединитель между двумя элементами"""
    def __init__(self, from_obj: Drawable, to_obj: Drawable,
                 type: str = "straight", **kwargs):
        self.from_obj = from_obj
        self.to_obj = to_obj
        self.type = type
        self.stroke = kwargs.get("stroke", "currentColor")
        self.stroke_width = kwargs.get("stroke_width", 2)
        self.stroke_dasharray = kwargs.get("stroke_dasharray", None)
        self.arrow = kwargs.get("arrow", True)
        self.label = kwargs.get("label", None)
        self.label_offset = kwargs.get("label_offset", 0)
        self.curve_offset = kwargs.get("curve_offset", 40)
        self.start_anchor = kwargs.get("start_anchor", "center")
        self.end_anchor = kwargs.get("end_anchor", "center")

        self.start_point: Optional[Point] = None
        self.end_point: Optional[Point] = None
        self.control_point: Optional[Point] = None
        self.update()

    def update(self):
        self.start_point = self.from_obj.get_anchor(self.start_anchor)
        self.end_point = self.to_obj.get_anchor(self.end_anchor)

        if self.type in ["curved", "bezier"]:
            mid_x = (self.start_point.x + self.end_point.x) / 2
            mid_y = (self.start_point.y + self.end_point.y) / 2
            dx = self.end_point.x - self.start_point.x
            dy = self.end_point.y - self.start_point.y
            perp_x = -dy
            perp_y = dx
            length = math.hypot(perp_x, perp_y) or 1
            perp_x = perp_x / length * self.curve_offset
            perp_y = perp_y / length * self.curve_offset
            self.control_point = Point(mid_x + perp_x, mid_y + perp_y)

    def draw(self, dwg: svgwrite.Drawing):
        if self.type == "straight":
            self._draw_straight(dwg)
        elif self.type in ["curved", "bezier"]:
            self._draw_curved(dwg)

        if self.label:
            self._draw_label(dwg)

    def _draw_straight(self, dwg: svgwrite.Drawing):
        path = dwg.path(
            d=f"M {self.start_point.x},{self.start_point.y} L {self.end_point.x},{self.end_point.y}",
            fill="none",
            stroke=self.stroke,
            stroke_width=self.stroke_width
        )
        if self.stroke_dasharray:
            path.stroke(dasharray=self.stroke_dasharray)
        if self.arrow:
            path.marker_end = self._get_arrow_marker(dwg)
        dwg.add(path)

    def _draw_curved(self, dwg: svgwrite.Drawing):
        path = dwg.path(
            d=f"M {self.start_point.x},{self.start_point.y} Q {self.control_point.x},{self.control_point.y} {self.end_point.x},{self.end_point.y}",
            fill="none",
            stroke=self.stroke,
            stroke_width=self.stroke_width
        )
        if self.stroke_dasharray:
            path.stroke(dasharray=self.stroke_dasharray)
        if self.arrow:
            path.marker_end = self._get_arrow_marker(dwg)
        dwg.add(path)

    def _draw_label(self, dwg: svgwrite.Drawing):
        if self.type == "straight":
            mid_x = (self.start_point.x + self.end_point.x) / 2
            mid_y = (self.start_point.y + self.end_point.y) / 2
            dx = self.end_point.x - self.start_point.x
            dy = self.end_point.y - self.start_point.y
            length = math.hypot(dx, dy) or 1
            perp_x = -dy / length * self.label_offset
            perp_y = dx / length * self.label_offset
            label_x = mid_x + perp_x
            label_y = mid_y + perp_y
        else:
            label_x = self.control_point.x
            label_y = self.control_point.y

        dwg.add(dwg.text(
            self.label,
            insert=(label_x, label_y),
            text_anchor="middle",
            font_size="14px",
            fill=self.stroke,
            font_family="Arial, sans-serif"
        ))

    def _get_arrow_marker(self, dwg: svgwrite.Drawing) -> str:
        marker_id = "arrow_marker"
        if not hasattr(dwg, '_arrow_marker_created'):
            defs = dwg.defs
            marker = dwg.marker(insert=(5, 5), size=(10, 10),
                               orient="auto", markerUnits="strokeWidth")
            marker.add(dwg.path(d="M 0 0 L 10 5 L 0 10 z", fill=self.stroke))
            defs.add(marker)
            marker_id = marker.get_id()
            dwg._arrow_marker_created = True
        return f"url(#{marker_id})"


class TextBox(Drawable):
    def __init__(self, text: str, font_size: int = 14,
                 fill: str = None, stroke: str = None,
                 padding: float = 8, **kwargs):
        super().__init__(**kwargs)
        self.text = text
        self.font_size = font_size
        self.fill = fill
        self.stroke = stroke
        self.padding = padding
        self._calculate_size()

    def _calculate_size(self):
        lines = self.text.split('\n')
        max_line_len = max(len(line) for line in lines)
        self.width = max_line_len * self.font_size * 0.6 + 2 * self.padding
        self.height = len(lines) * self.font_size * 1.4 + 2 * self.padding

    def draw(self, dwg: svgwrite.Drawing):
        dwg.add(dwg.rect(
            insert=(self.position.x - self.width/2, self.position.y - self.height/2),
            size=(self.width, self.height),
            rx=5,
            fill=self.fill or self._get_theme_color(dwg, "secondary"),
            stroke=self.stroke or self._get_theme_color(dwg, "accent"),
            stroke_width=1.5
        ))
        lines = self.text.split('\n')
        for i, line in enumerate(lines):
            y_offset = (i - len(lines)/2 + 0.5) * self.font_size * 1.4
            dwg.add(dwg.text(
                line,
                insert=(self.position.x, self.position.y + y_offset),
                text_anchor="middle",
                font_size=f"{self.font_size}px",
                fill=self.stroke or self._get_theme_color(dwg, "text"),
                font_family="Arial, sans-serif"
            ))

    def _get_theme_color(self, dwg, key):
        colors = {"accent": "#0ea5e9", "secondary": "#bfdbfe", "text": "#1e293b"}
        return colors.get(key, "#1e293b")

    def get_anchor(self, anchor: str = "center") -> Point:
        anchors = {
            "center": Point(self.position.x, self.position.y),
            "top": Point(self.position.x, self.position.y - self.height/2),
            "bottom": Point(self.position.x, self.position.y + self.height/2),
            "left": Point(self.position.x - self.width/2, self.position.y),
            "right": Point(self.position.x + self.width/2, self.position.y),
        }
        return anchors.get(anchor, anchors["center"])
