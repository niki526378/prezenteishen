"""
Менеджеры расположения элементов
"""
from typing import List
from .core import Drawable

class TreeLayout:
    """Дерево с корнем сверху"""
    def __init__(self, level_height: float = 100,
                 node_spacing: float = 80, center_x: float = 400):
        self.level_height = level_height
        self.node_spacing = node_spacing
        self.center_x = center_x

    def position_level(self, elements: List[Drawable], level: int):
        y = level * self.level_height
        count = len(elements)
        if count == 1:
            elements[0].move_to(self.center_x, y)
        else:
            total_width = (count - 1) * self.node_spacing
            start_x = self.center_x - total_width / 2
            for i, elem in enumerate(elements):
                x = start_x + i * self.node_spacing
                elem.move_to(x, y)
        return elements


class GridLayout:
    """Расположение элементов в сетке"""
    def __init__(self, spacing_x: float = 50, spacing_y: float = 50,
                 start_x: float = 0, start_y: float = 0):
        self.spacing_x = spacing_x
        self.spacing_y = spacing_y
        self.start_x = start_x
        self.start_y = start_y

    def position(self, element: Drawable, row: int, col: int):
        x = self.start_x + col * self.spacing_x
        y = self.start_y + row * self.spacing_y
        element.move_to(x, y)
        return element


class FlowLayout:
    """Горизонтальное или вертикальное расположение"""
    def __init__(self, direction: str = "horizontal",
                 spacing: float = 50, start_x: float = 0, start_y: float = 0):
        self.direction = direction
        self.spacing = spacing
        self.start_x = start_x
        self.start_y = start_y
        self.current_pos = 0

    def position(self, element: Drawable):
        if self.direction == "horizontal":
            x = self.start_x + self.current_pos
            y = self.start_y
            self.current_pos += self.spacing
        else:
            x = self.start_x
            y = self.start_y + self.current_pos
            self.current_pos += self.spacing

        element.move_to(x, y)
        return element
