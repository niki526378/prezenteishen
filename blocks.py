#!/usr/bin/env python3
"""
ВИЗУАЛЬНЫЕ ПРИМИТИВЫ — ИНЛАЙН РЕНДЕРИНГ
✓ Весь контент встраивается прямо в HTML (не файлы!)
✓ Формулы остаются в формате $...$ для рендеринга KaTeX
✓ Диаграммы как инлайн SVG
✓ Текст как обычный HTML с поддержкой формул
✓ ИСПРАВЛЕНО: прозрачность применяется ТОЛЬКО к фону, не к тексту
"""
import re
from pathlib import Path
import sys
import os

# 📏 Размеры элементов
FORMULA_WIDTH_MM = 90.0
DIAGRAM_WIDTH_MM = 50.0
DIAGRAM_HEIGHT_MM = 75.0
MAX_CONTENT_WIDTH_MM = 145.0
MAX_TABLE_WIDTH_MM = 145.0

# 📍 Позиционирование
CONTENT_Y_START_MM = 25.0
CONTENT_MAX_HEIGHT_MM = 125.0  # ← Оставить запас под номер слайда (157.5 - 25 - 10 - 7.5 ≈ 117.5 → округлим до 125)
MARGIN_MM = 10.0


# ══════════════════════════════════════════════════════════════════════════════
# 🎛️ КОНФИГУРАЦИЯ (ТОЛЬКО отступы между блоками)
# ══════════════════════════════════════════════════════════════════════════════
BLOCK_PADDING_MM = 2.5          # ← Внутренние отступы блоков (в стилях)
TEXT_BLOCK_SPACING_MM = 6.0     # ← Отступ МЕЖДУ текстовыми блоками
FORMULA_BLOCK_SPACING_MM = 5.0  # ← Отступ МЕЖДУ формулами
DIAGRAM_BLOCK_SPACING_MM = 6.0  # ← Отступ МЕЖДУ диаграммами
TABLE_BLOCK_SPACING_MM = 6.0    # ← Отступ МЕЖДУ таблицами

# 🔤 Шрифты
TITLE_FONT_SIZE_PT = 20
CONTENT_FONT_SIZE_PT = 16
TABLE_FONT_SIZE_PT = 13
FORMULA_FONT_SIZE_PT = 18
LINE_HEIGHT_MULTIPLIER = 1.45

# 📏 Размеры элементов
LEFT_COLUMN_X_MM = 5.0          # ← Позиция левой колонки
RIGHT_COLUMN_X_MM = 180.0       # ← Позиция правой колонки


# 📏 Фиксированные размеры
FORMULA_HEIGHT_MM = 19.0        # ← Увеличено для надёжности



FORMULA_HORIZONTAL_PADDING_MM = 5.0  # ← Горизонтальные отступы формул


# 📐 Размеры слайда
SLIDE_WIDTH_MM = 280.0
SLIDE_HEIGHT_MM = 157.5

# 📍 Позиционирование
TITLE_Y_START_MM = 6.0



from themes import get_theme



PROJECT_ROOT = Path.cwd().resolve()

# ══════════════════════════════════════════════════════════════════════════════
# 📝 ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ
# ══════════════════════════════════════════════════════════════════════════════



def _escape_xml(text: str) -> str:
    """
    Экранируем ТОЛЬКО &, <, > — НО сохраняем:
    • Блочные формулы $$...$$
    • Инлайн формулы $...$ (одиночные $)
    • Теги <strong> для жирного текста
    ←←← ИСПРАВЛЕНО: корректное распознавание инлайн формул в таблицах
    """
    # Шаг 1: Сохраняем ВСЕ формулы в плейсхолдерах (сначала блочные, потом инлайн)
    formulas = []

    def save_formula(match):
        formulas.append(match.group(0))
        return f"__FORMULA_{len(formulas)-1}__"

    # Блочные формулы $$...$$ (жадный поиск)
    text = re.sub(r'\$\$.*?\$\$', save_formula, text)

    # ←←← КЛЮЧЕВОЕ ИЗМЕНЕНИЕ: инлайн формулы с негативными просмотрами
    # (?<!\$) — не после $, (?!\$) — не перед $
    # Это гарантирует, что $$ не будет захвачен как два инлайн-маркера
    text = re.sub(r'(?<!\$)\$(?!\$).*?(?<!\$)\$(?!\$)', save_formula, text)

    # Шаг 2: Сохраняем <strong> теги
    strong_tags = []
    def save_strong(match):
        strong_tags.append(match.group(0))
        return f"__STRONG_{len(strong_tags)-1}__"

    text = re.sub(r'<strong>.*?</strong>', save_strong, text)

    # Шаг 3: Экранируем остальное
    text = text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

    # Шаг 4: Восстанавливаем теги и формулы
    for i, tag in enumerate(strong_tags):
        text = text.replace(f"__STRONG_{i}__", tag)

    for i, formula in enumerate(formulas):
        text = text.replace(f"__FORMULA_{i}__", formula)

    return text


def _calculate_text_height_mm(text: str) -> float:
    """
    ТОЧНЫЙ расчет высоты текста с учетом реального содержимого
    ←←← ИСПРАВЛЕНО: учитываем реальные строки и абзацы
    """
    # Разбиваем на абзацы (двойные переносы)
    paragraphs = [p.strip() for p in text.strip().split('\n') if p.strip()]

    if not paragraphs:
        return 0.0

    total_height = 0.0
    line_height_mm = 6.5  # Высота одной строки

    for para in paragraphs:
        # Считаем строки в абзаце (одинарные переносы)
        lines = para.split('\n')
        para_lines = len(lines)
        total_height += para_lines * line_height_mm

    # Добавляем отступы МЕЖДУ абзацами (кроме последнего)
    if len(paragraphs) > 1:
        total_height += (len(paragraphs) - 1) * 3.0  # 3mm между абзацами

    # Добавляем небольшой запас сверху и снизу для безопасности
    total_height += 4.0

    return total_height


def apply_bold_markdown(text: str) -> str:
    """
    Заменяет **текст** на <strong>текст</strong>
    ←←← ИСПРАВЛЕНО: звёздочки удаляются, текст становится жирным
    """
    # Заменяем **текст** на <strong>текст</strong>
    return re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', text)


# ══════════════════════════════════════════════════════════════════════════════
# 🎨 БЛОКИ ВИЗУАЛИЗАЦИИ (ИНЛАЙН)
# ══════════════════════════════════════════════════════════════════════════════

def create_title_html(text: str, width_mm: float = None, theme: str = "dark_blue") -> str:
    """Заголовок слайда как инлайн текст"""
    if width_mm is None:
        width_mm = SLIDE_WIDTH_MM - 2 * MARGIN_MM

    colors = get_theme(theme)
    safe_text = _escape_xml(text.strip())

    return f"""
        <div style="
            position: absolute;
            left: {MARGIN_MM}mm;
            top: {TITLE_Y_START_MM}mm;
            width: {width_mm}mm;
            text-align: center;
            color: {colors['title']};
            font-size: {TITLE_FONT_SIZE_PT}px;
            font-weight: bold;
            font-family: Arial, sans-serif;
            margin: 0;
        ">{safe_text}</div>
    """

def create_text_content(text: str, theme: str = "dark_blue") -> str:
    """
    Текст с ТОЧНЫМ расчетом высоты и минимальными отступами
    ←←← ИСПРАВЛЕНО: минимальные внутренние отступы
    ←←← ДОБАВЛЕНО: поддержка иерархических структур (├──, └──, │)
    """
    colors = get_theme(theme)

    # ←←← ПРОВЕРКА НА ИЕРАРХИЧЕСКУЮ СТРУКТУРУ
    if any(marker in text for marker in ['├──', '└──', '│']):
        # Для иерархий используем <pre> для сохранения отступов и выравнивания
        safe_text = _escape_xml(text.strip())
        return f"""
<div style="
background-color: {colors['subtle_bg']};
background-opacity: 0.3;
padding: {2.5}mm;
border-radius: {4.0}mm;
width: {MAX_CONTENT_WIDTH_MM}mm;
">
<pre style="
color: {colors['text']};
font-family: 'DejaVu Sans Mono', monospace;
font-size: {CONTENT_FONT_SIZE_PT-1}px;
line-height: {LINE_HEIGHT_MULTIPLIER};
margin: 0;
white-space: pre-wrap;
word-wrap: break-word;
hyphens: auto;
">{safe_text}</pre>
</div>
"""

    # ←←← СТАНДАРТНАЯ ОБРАБОТКА ОБЫЧНОГО ТЕКСТА
    # ←←← МИНИМАЛЬНЫЕ внутренние отступы
    inner_padding = 2.5

    # Разбиваем на абзацы
    paragraphs = [p.strip() for p in text.strip().split('\n\n') if p.strip()]
    paragraph_html = []

    for i, para in enumerate(paragraphs):
        # Обрабатываем строки внутри абзаца
        lines = para.split('\n')
        line_html = []
        for line in lines:
            safe_line = _escape_xml(line.strip())
            line_html.append(safe_line)

        para_content = '<br>'.join(line_html)
        paragraph_html.append(f'<p style="margin: 0 0 {3.0}px 0; line-height: {LINE_HEIGHT_MULTIPLIER};">{para_content}</p>')

    content_html = '\n'.join(paragraph_html)

    return f"""
<div style="
background-color: {colors['subtle_bg']};
background-opacity: 0.3;
padding: {inner_padding}mm;  /* ← Минимальные отступы */
border-radius: {4.0}mm;
width: {MAX_CONTENT_WIDTH_MM}mm;
word-wrap: break-word;
overflow-wrap: break-word;
hyphens: auto;
">
<div style="
color: {colors['text']};
font-family: Arial, sans-serif;
font-size: {CONTENT_FONT_SIZE_PT}px;
line-height: {LINE_HEIGHT_MULTIPLIER};
opacity: 1.0;
">
{content_html}
</div>
</div>
"""

def create_formula_block(formula: str, theme: str = "dark_blue") -> str:
    """Формула как инлайн блок с возможностью добавления подписи"""
    colors = get_theme(theme)
    return f"""
    <div style="
        background-color: {colors['primary']};
        background-opacity: 0.4;  /* ← Прозрачность ТОЛЬКО фона */
        padding: {BLOCK_PADDING_MM}mm;
        border-radius: {3.0}mm;
        text-align: center;
        margin-left: {BLOCK_PADDING_MM}mm;   /* ← Отступ слева */
        margin-right: {BLOCK_PADDING_MM}mm;  /* ← Отступ справа */
    ">
        <div class="katex-formula" style="
            color: {colors['text']};
            font-size: {FORMULA_FONT_SIZE_PT}px;
            font-family: Arial, sans-serif;
            opacity: 1.0;  /* ← Формула НЕ прозрачная */
        ">
            $${formula}$$
        </div>
    </div>
    """

def create_formula_with_caption(formula: str, caption: str = None, theme: str = "dark_blue") -> str:
    """
    Формула с поддержкой многострочного отображения и авто-шириной
    ←←← ИСПРАВЛЕНО: корректная обработка \\ как переноса строки
    """
    colors = get_theme(theme)

    # ←←← КЛЮЧЕВОЕ ИЗМЕНЕНИЕ: автоматически оборачиваем формулы с \\ в окружение 'aligned'
    if '\\\\' in formula and not any(env in formula for env in ['\\begin{aligned}', '\\begin{split}', '\\begin{gather}']):
        # Заменяем \\ на корректный синтаксис для aligned
        formula = formula.replace('\\\\', r' \\ ')
        formula = r'\begin{aligned} ' + formula + r' \end{aligned}'

    # ←←← ОПТИМАЛЬНАЯ ШИРИНА: таблица подстраивается под содержимое
    content = f"""
<table style="
background-color: {colors['primary']};
background-opacity: 0.4;
border-radius: {3.0}mm;
border-collapse: separate;
border-spacing: 0;
width: auto;  /* ← Авто-ширина под формулу */
margin: 0 auto;
">
<tr>
<td style="
padding: {BLOCK_PADDING_MM}mm {FORMULA_HORIZONTAL_PADDING_MM}mm;
text-align: center;
vertical-align: middle;
min-width: 50mm;  /* ← Минимальная ширина для читаемости */
">
<div class="katex-formula" style="
color: {colors['text']};
font-size: {FORMULA_FONT_SIZE_PT}px;
font-family: Arial, sans-serif;
opacity: 1.0;
line-height: 1.4;
margin: 0;
">
$${formula}$$
</div>
"""
    if caption:
        content += f"""
<div style="
margin-top: 2mm;
color: {colors['text_secondary']};
font-size: 12px;
font-family: Arial, sans-serif;
font-style: italic;
opacity: 1.0;
">
{caption}
</div>
"""
    content += """
</td>
</tr>
</table>
"""
    return content

def create_diagram_block(description: str, diagram_type: str,
                        width_mm: float = None, height_mm: float = None,
                        theme: str = "dark_blue", slide_id: int = 1) -> str:
    """
    Возвращает: инлайн SVG диаграммы
    """
    if width_mm is None:
        width_mm = DIAGRAM_WIDTH_MM
    if height_mm is None:
        height_mm = DIAGRAM_HEIGHT_MM

    try:
        sys.path.insert(0, str(PROJECT_ROOT))
        from diagram_generator import diagram_to_inline_svg

        # Получаем инлайн SVG
        svg = diagram_to_inline_svg(
            description,
            diagram_type,
            width_mm=width_mm,
            height_mm=height_mm,
            theme=theme,
            slide_id=slide_id
        )
        return svg

    except Exception as e:
        print(f"⚠️ Ошибка диаграммы '{diagram_type}': {e}", file=sys.stderr)
        colors = get_theme(theme)
        safe_desc = _escape_xml(description[:30])

        return f"""
            <svg width="{width_mm}mm" height="{height_mm}mm" xmlns="http://www.w3.org/2000/svg">
                <rect x="0" y="0" width="{width_mm}mm" height="{height_mm}mm" 
                      fill="{colors['secondary']}" opacity="0.3" rx="4mm" ry="4mm"/>
                <text x="{width_mm/2}mm" y="{height_mm/2 - 5}mm" font-size="13pt" 
                      fill="{colors['text_secondary']}" font-family="Arial, sans-serif" text-anchor="middle">
                    Диаграмма
                </text>
                <text x="{width_mm/2}mm" y="{height_mm/2 + 8}mm" font-size="10pt" 
                      fill="{colors['text_secondary']}" font-family="Arial, sans-serif" text-anchor="middle">
                    {safe_desc}...
                </text>
            </svg>
        """

def create_table_html(data: list, theme: str = "dark_blue") -> tuple[str, float]:
    """
    Создаёт таблицу из списка списков и возвращает её высоту
    ←←← ИСПРАВЛЕНО: жирный текст **...** корректно обрабатывается в ячейках
    ←←← ИСПРАВЛЕНО: слова разрываются по слогам, цифры НЕ разрываются
    """
    colors = get_theme(theme)
    if not data or not isinstance(data, list):
        return "", 0.0

    # Количество строк (заголовок + данные)
    row_count = len(data)
    # Фиксированная высота строки таблицы
    row_height_mm = 8.0
    # Высота таблицы БЕЗ двойного учета отступов
    table_height_mm = row_count * row_height_mm + 4.0  # ← +4мм запаса

    # ←←← КЛЮЧЕВОЕ ИЗМЕНЕНИЕ: таблица с авто-шириной
    table_html = f"""
<div style="
background-color: {colors['table_cell']};
background-opacity: 0.3;
padding: {BLOCK_PADDING_MM}mm;
border-radius: {3.0}mm;
max-width: {MAX_TABLE_WIDTH_MM}mm;
width: auto;
overflow: hidden;
margin: 0 auto;
">
<table style="
width: 100%;
border-collapse: collapse;
color: {colors['text']};
font-family: Arial, sans-serif;
font-size: {TABLE_FONT_SIZE_PT}px;
table-layout: auto;
">
"""
    # Заголовок таблицы
    if row_count > 0:
        table_html += "<thead><tr>"
        for cell in data[0]:
            # ←←← ПРИМЕНЯЕМ жирный шрифт ДО экранирования
            processed_cell = apply_bold_markdown(str(cell))
            table_html += f'<th style="padding: 2mm; text-align: left; background-color: {colors["table_header"]}; border-bottom: 1px solid {colors["accent"]}; hyphens: auto; word-break: keep-all;">{_escape_xml(processed_cell)}</th>'
        table_html += "</tr></thead>\n<tbody>"

        # Данные таблицы
        for row in data[1:]:
            table_html += "<tr>"
            for cell in row:
                # ←←← ПРИМЕНЯЕМ жирный шрифт ДО экранирования
                processed_cell = apply_bold_markdown(str(cell))
                # ←←← ГЛАВНОЕ: разрыв слов по слогам, но цифры НЕ разрываются
                table_html += f'<td style="padding: 2mm; text-align: left; border-bottom: 1px solid {colors["secondary"]}; hyphens: auto; word-break: keep-all; overflow-wrap: break-word;">{_escape_xml(processed_cell)}</td>'
            table_html += "</tr>\n"
        table_html += "</tbody>"
    table_html += "</table>\n</div>"

    return table_html, table_height_mm

#DEBUG_LAYOUT = True


def create_slide_html(slide_data, slide_idx: int, theme: str = "dark_blue") -> str:
    """Сборка слайда с CSS Grid вместо таблицы"""
    colors = get_theme(theme)
    html = f'<div class="slide">\n'

    # Заголовок
    title_html = create_title_html(slide_data["title"], theme=theme)
    html += f'  {title_html}\n'

    # Доступная ширина контента
    CONTENT_AREA_WIDTH = SLIDE_WIDTH_MM - 2 * MARGIN_MM  # 260 мм

    # Ширина правой колонки = остаток после левой колонки и gap
    RIGHT_COLUMN_WIDTH = CONTENT_AREA_WIDTH - MAX_CONTENT_WIDTH_MM - 10  # 105 мм


    # === GRID-КОНТЕЙНЕР ===
    html += f"""
<div style="
position: absolute;
left: {MARGIN_MM}mm;
top: {CONTENT_Y_START_MM}mm;
width: {SLIDE_WIDTH_MM - 2 * MARGIN_MM}mm;
height: {CONTENT_MAX_HEIGHT_MM}mm;
display: grid;
grid-template-columns: {MAX_CONTENT_WIDTH_MM}mm {RIGHT_COLUMN_WIDTH}mm;
grid-template-rows: 1fr;
gap: 10mm;
overflow: hidden;
align-items: start;  /* ← КЛЮЧЕВОЕ: выравнивание по верху */
">
"""
    # Левая колонка: текст, формулы, таблицы
    left_content = ""
    for elem in slide_data.get("elements", []):
        if elem["type"] == "text":
            processed_content = apply_bold_markdown(elem["content"])
            text_html = create_text_content(processed_content, theme=theme)
            left_content += f'<div style="margin-bottom: {TEXT_BLOCK_SPACING_MM}mm;">{text_html}</div>\n'
        elif elem["type"] == "table":
            table_html, _ = create_table_html(elem["content"], theme=theme)
            left_content += f'<div style="margin-bottom: {TABLE_BLOCK_SPACING_MM}mm;">{table_html}</div>\n'
        elif elem["type"] == "formula":
            formula_html = create_formula_with_caption(elem["content"], None, theme=theme)
            left_content += f'<div style="margin-bottom: {FORMULA_BLOCK_SPACING_MM}mm;">{formula_html}</div>\n'

    html += f'  <div style="overflow: hidden; align-self: start;">{left_content}</div>\n'

    # Правая колонка: диаграммы
    right_content = ""
    for elem in slide_data.get("elements", []):
        if elem["type"] == "diagram":
            diagram_svg = create_diagram_block(
                description=elem["content"],
                diagram_type=elem.get("diagram_type", "flow"),
                theme=theme,
                slide_id=slide_idx
            )

            right_content += f'''
                <div style="
                    margin-bottom: {DIAGRAM_BLOCK_SPACING_MM}mm;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    width: 100%;
                ">{diagram_svg}</div>
                '''

    html += f'  <div style="overflow: visible; align-self: start;">{right_content}</div>\n'
    html += '</div>\n'  # закрываем grid

    # Номер слайда
    html += f'  <div class="slide-number" style="position: absolute; bottom: {MARGIN_MM}mm; right: {MARGIN_MM}mm; color: {colors["accent"]}; font-family: Arial, sans-serif; font-size: 10pt; opacity: 0.8;">{slide_idx}</div>\n'
    html += '</div>\n'
    return html

def create_presentation_html(slides: list, theme: str = "dark_blue") -> str:
    """Сборка полного HTML с поддержкой тем"""
    colors = get_theme(theme)  # ← Получаем тему из централизованного файла

    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Интеллектуальные системы и искусственный интеллект</title>
<!-- KaTeX для рендеринга формул -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"></script>
<style>
@page {{
    size: {SLIDE_WIDTH_MM}mm {SLIDE_HEIGHT_MM}mm;
    margin: 0;
}}
html, body {{
    margin: 0;
    padding: 0;
    background-color: {colors["bg"]};
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
    color: {colors["text"]};
    font-family: Arial, sans-serif;
}}
.slide {{
    width: {SLIDE_WIDTH_MM}mm;
    height: {SLIDE_HEIGHT_MM}mm;
    page-break-after: always;
    position: relative;
    background-color: {colors["bg"]};
    overflow: hidden;
}}
* {{
    color: {colors["text"]} !important;
}}
.slide-number {{
    color: {colors["accent"]} !important;
}}
.katex {{
    font-size: 1.1em !important;
    color: {colors["text"]} !important;
    opacity: 1.0 !important;
}}
.katex-display {{
    margin: 0 !important;
}}
.katex-html {{
    color: {colors["text"]} !important;
    opacity: 1.0 !important;
}}
.katex-mathml {{
    color: {colors["text"]} !important;
    opacity: 1.0 !important;
}}
.katex-formula {{
    opacity: 1.0 !important;
}}
div[style*="color"] {{
    color: {colors["text"]} !important;
    opacity: 1.0 !important;
}}
div[style*="background-color"] {{
    background-color: {colors['subtle_bg']} !important;
}}
div[style*="background-opacity"] {{
    opacity: 1.0 !important;
}}

/* === DEBUG LAYOUT BORDERS (удалить или отключить в продакшене) === */
.debug-table {{
    outline: 1px dashed #ff6b6b !important;
}}
.debug-table td {{
    border: 1px solid rgba(0, 255, 0, 0.3) !important;
}}

</style>
</head>
<body>
{"".join(create_slide_html(slide, idx+1, theme) for idx, slide in enumerate(slides))}
<script>
window.addEventListener('load', function() {{
    console.log('KaTeX: запуск рендеринга формул...');
    renderMathInElement(document.body, {{
        delimiters: [
            {{left: '$$', right: '$$', display: true}},
            {{left: '$', right: '$', display: false}}
        ],
        throwOnError: false
    }});
    console.log('KaTeX: рендеринг завершен');
}});
</script>
</body>
</html>"""
