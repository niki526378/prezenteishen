#!/usr/bin/env python3
"""
ИНТЕГРАЦИЯ С МОДУЛЯМИ ДИАГРАММ — МИНИМАЛЬНАЯ РАБОЧАЯ ВЕРСИЯ
✓ Без сложного масштабирования (браузер сам масштабирует через viewBox)
✓ Решение ошибки относительных импортов через __init__.py
✓ Сохранение 100% совместимости с оригинальным проектом
"""
import sys
from pathlib import Path

# Создаём __init__.py если его нет (решает проблему "attempted relative import")
diagrams_dir = Path("diagrams")
if diagrams_dir.exists() and not (diagrams_dir / "__init__.py").exists():
    (diagrams_dir / "__init__.py").write_text("# Required for package imports\n", encoding="utf-8")

# Ленивая загрузка модулей диаграмм
HAS_DIAGRAMS = False
try:
    sys.path.insert(0, str(Path.cwd()))
    from diagrams import generate_diagram
    HAS_DIAGRAMS = True
except ImportError as e:
    print(f"⚠️  Модуль диаграмм недоступен: {e}", file=sys.stderr)

# ←←← ЕДИНЫЙ РАЗМЕР ДЛЯ ВСЕХ ДИАГРАММ (оптимальный для правой колонки)
DIAGRAM_WIDTH = 760
DIAGRAM_HEIGHT = 950


from themes import get_diagram_theme

def diagram_to_inline_svg(description: str, diagram_type: str,
                         width_mm: float = 100.0, height_mm: float = 130.0,
                         theme: str = "dark_blue", slide_id: int = 1) -> str:
    """Генерация диаграммы как инлайн SVG с корректным масштабированием"""
    if not HAS_DIAGRAMS:
        from themes import get_theme
        colors = get_theme(theme)
        safe_desc = description[:30].replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        return (
            f'<svg width="{width_mm}mm" height="{height_mm}mm" xmlns="http://www.w3.org/2000/svg">'
            f'<rect x="0" y="0" width="{width_mm}mm" height="{height_mm}mm" '
            f'fill="{colors["secondary"]}" opacity="0.3" rx="4mm" ry="4mm"/>'
            f'<text x="{width_mm/2}mm" y="{height_mm/2 - 5}mm" font-size="13pt" '
            f'fill="{colors["text_secondary"]}" font-family="Arial, sans-serif" text-anchor="middle">'
            f'Диаграмма</text>'
            f'<text x="{width_mm/2}mm" y="{height_mm/2 + 8}mm" font-size="10pt" '
            f'fill="{colors["text_secondary"]}" font-family="Arial, sans-serif" text-anchor="middle">'
            f'{safe_desc}...</text></svg>'
        )

    diagram_theme = "light_gradient" if theme == "light" else "dark_blue_gradient"

    # ←←← ОПРЕДЕЛЯЕМ РАЗМЕРЫ ДИАГРАММЫ И КОНТЕЙНЕРА
    diag_width, diag_height = 760, 950
    target_width_mm, target_height_mm = width_mm, height_mm

    try:
        svg_path = generate_diagram(
            diagram_name=diagram_type,
            description=description,
            width=diag_width,
            height=diag_height,
            theme=diagram_theme,
            slide_id=slide_id,
            output_dir="output/diagrams"
        )
        print(f"✅ Диаграмма '{diagram_type}' сохранена: {svg_path}", file=sys.stderr)
    except Exception as e:
        import traceback
        print(f"❌ СБОЙ при генерации диаграммы '{diagram_type}': {e}", file=sys.stderr)
        traceback.print_exc()
        from themes import get_theme
        colors = get_theme(theme)
        return (
            f'<svg width="{target_width_mm}mm" height="{target_height_mm}mm" viewBox="0 0 {diag_width} {diag_height}" '
            f'preserveAspectRatio="xMidYMin meet" xmlns="http://www.w3.org/2000/svg">'
            f'<rect width="{diag_width}" height="{diag_height}" fill="{colors["secondary"]}" opacity="0.3"/>'
            f'<text x="{diag_width/2}" y="{diag_height/2}" font-size="24" fill="#ff6b6b" text-anchor="middle">Ошибка: {diagram_type}</text>'
            f'</svg>'
        )

    # Чтение SVG
    with open(svg_path, 'r', encoding='utf-8') as f:
        content = f.read()
    start = content.find('<svg')
    end = content.rfind('</svg>') + 7
    if start == -1 or end == -1:
        raise ValueError(f"Неверный формат SVG файла: {svg_path}")
    svg = content[start:end]

    if 'overflow' not in svg:
        svg = svg.replace('<svg ', '<svg overflow="visible" ', 1)

    # ←←← КРИТИЧЕСКИ ВАЖНО: правильная последовательность обработки
    import re

    # 1. СНАЧАЛА удаляем ВСЕ width/height (в пикселях ИЛИ мм)
    svg = re.sub(r'\b(width|height)="[^"]*"', '', svg)

    # 2. ЗАТЕМ добавляем/заменяем ПРАВИЛЬНЫЙ viewBox
    viewBox_value = f"0 0 {diag_width} {diag_height}"
    if 'viewBox' not in svg:
        svg = svg.replace('<svg', f'<svg viewBox="{viewBox_value}"', 1)
    else:
        svg = re.sub(r'viewBox="[^"]*"', f'viewBox="{viewBox_value}"', svg, count=1)

    # 3. ПОТОМ устанавливаем размеры контейнера В ММ
    #svg = svg.replace('<svg', f'<svg width="{target_width_mm}mm" height="{target_height_mm}mm"', 1)

    # 4. И НАКОНЕЦ добавляем/заменяем preserveAspectRatio
    if 'preserveAspectRatio' not in svg:
        svg = svg.replace('<svg', '<svg preserveAspectRatio="xMidYMid meet"', 1)
    else:
        svg = re.sub(r'preserveAspectRatio="[^"]*"', 'preserveAspectRatio="xMidYMid meet"', svg, count=1)

    # ←←← ДИАГНОСТИКА (временно для отладки)

    print(f"\n📊 [{diagram_type}] {diag_width}×{diag_height} пикс → {target_width_mm}×{target_height_mm} мм", file=sys.stderr)
    print(f"   viewBox: {viewBox_value}", file=sys.stderr)
    print(f"   preserveAspectRatio: xMidYMin meet", file=sys.stderr)
    print(f"   Соотношение диаграммы: {diag_width/diag_height:.2f}", file=sys.stderr)
    print(f"   Соотношение контейнера: {target_width_mm/target_height_mm:.2f}\n", file=sys.stderr)

    return svg
