#!/usr/bin/env python3
"""
РЕНДЕРЕР СЛАЙДОВ В HTML+SVG
Корректная обработка путей через PROJECT_ROOT
"""
from pathlib import Path
from blocks import create_title_block, create_content_block, create_highlight_block, PROJECT_ROOT
from diagram_generator import generate_diagram  # ← ПРАВИЛЬНЫЙ импорт

SLIDE_WIDTH_MM = 280.0
SLIDE_HEIGHT_MM = 157.5
MARGIN_MM = 15.0

def render_slide(slide_data: dict, slide_idx: int, theme: str = "dark_blue") -> str:
    """
    Рендеринг одного слайда в HTML с корректными относительными путями к ассетам

    Структура путей:
      Слайд: output/slides/slide_01.html
      Ассет: output/assets/text/file.svg
      Относительный путь от слайда к ассету: ../assets/text/file.svg
    """
    # Генерация заголовка как SVG
    title_svg_path = create_title_block(slide_data["title"], width_mm=SLIDE_WIDTH_MM - 2 * MARGIN_MM, theme=theme)

    # Преобразование пути ассета в относительный от слайда
    def to_slide_relative(asset_path: str) -> str:
        if asset_path.startswith("output/"):
            return "../" + asset_path[7:]  # len("output/") = 7
        return asset_path

    # Сборка элементов контента
    content_elements = []
    for elem in slide_data.get("elements", []):
        if elem["type"] == "text":
            content_svg = create_content_block(
                text=elem["content"],
                width_mm=130.0,
                height_mm=80.0,
                theme=theme
            )
            content_elements.append({
                "type": "svg",
                "path": to_slide_relative(content_svg),
                "x_mm": MARGIN_MM,
                "y_mm": 42.0
            })

        elif elem["type"] == "highlight":
            highlight_svg = create_highlight_block(
                text=elem["content"],
                width_mm=220.0,
                theme=theme
            )
            content_elements.append({
                "type": "svg",
                "path": to_slide_relative(highlight_svg),
                "x_mm": MARGIN_MM + 30.0,
                "y_mm": 120.0
            })

        elif elem["type"] in ("diagram", "formula"):
            svg_path = generate_diagram(
                description=elem["content"],
                diagram_type=elem.get("diagram_type", "flowchart"),
                width=600,
                height=450,
                theme=theme,
                slide_id=slide_idx
            )
            content_elements.append({
                "type": "svg",
                "path": to_slide_relative(svg_path),
                "x_mm": 155.0,
                "y_mm": 42.0
            })

    # Формирование HTML
    html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Слайд {slide_idx}: {slide_data["title"]}</title>
    <style>
        body {{
            margin: 0;
            padding: 0;
            width: {SLIDE_WIDTH_MM}mm;
            height: {SLIDE_HEIGHT_MM}mm;
            background-color: #0a192f;
            overflow: hidden;
        }}
        .slide {{
            position: relative;
            width: 100%;
            height: 100%;
        }}
        .element {{
            position: absolute;
        }}
        .slide-number {{
            position: absolute;
            bottom: {MARGIN_MM}mm;
            right: {MARGIN_MM}mm;
            color: #64ffda;
            font-family: Arial, sans-serif;
            font-size: 10pt;
            opacity: 0.8;
        }}
    </style>
</head>
<body>
    <div class="slide">
        <!-- Заголовок -->
        <div class="element" style="left: {MARGIN_MM}mm; top: {MARGIN_MM}mm;">
            <object type="image/svg+xml" data="{to_slide_relative(title_svg_path)}" width="{SLIDE_WIDTH_MM - 2 * MARGIN_MM}mm" height="25mm"></object>
        </div>
"""

    for elem in content_elements:
        html += f"""        <div class="element" style="left: {elem['x_mm']}mm; top: {elem['y_mm']}mm;">
            <object type="image/svg+xml" data="{elem['path']}" width="130mm" height="80mm"></object>
        </div>
"""

    html += f"""        <div class="slide-number">{slide_idx}</div>
    </div>
</body>
</html>"""

    return html


def render_all_slides(content: dict, output_dir: str = "output/slides") -> list:
    """Рендеринг всех слайдов с корректными путями"""
    abs_output_dir = PROJECT_ROOT / output_dir
    abs_output_dir.mkdir(parents=True, exist_ok=True)

    slide_files = []
    theme = content["metadata"].get("theme", "dark_blue")

    for slide_idx, slide_data in enumerate(content["slides"], 1):
        html_content = render_slide(slide_data, slide_idx, theme)
        slide_file = abs_output_dir / f"slide_{slide_idx:02d}.html"
        slide_file.write_text(html_content, encoding="utf-8")

        slide_files.append(str(slide_file.relative_to(PROJECT_ROOT)))
        print(f"✅ Слайд {slide_idx}: {slide_data['title']}")

    return slide_files
