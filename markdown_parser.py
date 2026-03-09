#!/usr/bin/env python3
"""
ПАРСЕР С БЕЗОПАСНОЙ ПОДДЕРЖКОЙ ТАБЛИЦ
Работает без зависаний за счет простой линейной обработки строк
"""
import re
from pathlib import Path
from typing import Dict

class SlideElement:
    TEXT = "text"
    TITLE = "title"
    DIAGRAM = "diagram"
    FORMULA = "formula"
    TABLE = "table"  # Новый тип для таблиц

def parse_markdown(md_path: str = "content/presentation.md") -> Dict:
    content = Path(md_path).read_text(encoding="utf-8")

    # ══════════════════════════════════════════════════════════════════════════════
    # ЧТЕНИЕ МЕТАДАННЫХ ИЗ НАЧАЛА ФАЙЛА
    # ══════════════════════════════════════════════════════════════════════════════
    metadata = {
        "title": "Интеллектуальные системы и искусственный интеллект",
        "theme": "dark_blue",  # ← По умолчанию темная
        "slide_count": 0
    }

    # Поиск метаданных в формате YAML frontmatter
    if content.startswith('---'):
        end_meta = content.find('\n---\n', 3)
        if end_meta != -1:
            meta_section = content[3:end_meta]
            for line in meta_section.strip().split('\n'):
                if ':' in line:
                    key, value = line.split(':', 1)
                    key = key.strip()
                    value = value.strip()
                    if key == 'theme':
                        metadata['theme'] = value
                        print(f"🎨 Выбрана тема: {value}")
            # Удаляем метаданные из контента
            content = content[end_meta + 4:]


    # Разделение на слайды по --- на отдельной строке
    slide_texts = re.split(r'\n^---$', content, flags=re.MULTILINE)
    slides = []

    for idx, slide_text in enumerate(slide_texts, 1):
        slide = {"slide_id": idx, "title": "", "elements": []}

        # Разбиваем слайд на строки БЕЗ удаления пустых строк
        lines = slide_text.split('\n')
        if not lines:
            continue

        # Поиск заголовка (первый # или ##)
        for line in lines:
            line = line.strip()
            if line.startswith('# '):
                slide["title"] = line[2:].strip()
                break
            elif line.startswith('## '):
                slide["title"] = line[3:].strip()
                break

        # Обработка элементов с линейным проходом по индексам
        i = 0
        while i < len(lines):
            line = lines[i].strip()

            # Пропускаем пустые строки и заголовки
            if not line or line.startswith('#'):
                i += 1
                continue

            # Диаграммы: ![диаграмма:описание](тип)
            diag_match = re.match(r'!\[диаграмма:(.+?)\]\((.+?)\)', line)
            if diag_match:
                slide["elements"].append({
                    "type": SlideElement.DIAGRAM,
                    "content": diag_match.group(1).strip(),
                    "diagram_type": diag_match.group(2).strip()
                })
                i += 1
                continue

            # Формулы блочные: $$формула$$

            if line.startswith('$$') and line.endswith('$$'):
                formula_content = line[2:-2].strip()
                # Сохраняем \\ как есть для многострочных формул в KaTeX
                slide["elements"].append({
                    "type": SlideElement.FORMULA,
                    "content": formula_content
                })
                i += 1
                continue

            # Распознавание таблиц: строка должна содержать МИНИМУМ 2 разделителя | с текстом между ними
            # И НЕ должна быть формулой (не начинается и не заканчивается на $$)
            if '|' in line and not (line.strip().startswith('$$') and line.strip().endswith('$$')):
                # ←←← КЛЮЧЕВАЯ ПРОВЕРКА: строка таблицы должна иметь структуру | ячейка | ячейка |
                # Считаем "настоящие" разделители |, которые НЕ находятся внутри формул
                cleaned_line = line
                # Удаляем содержимое формул из строки для анализа структуры
                cleaned_line = re.sub(r'\$\$.*?\$\$', '', cleaned_line)
                cleaned_line = re.sub(r'\$[^$]*?\$', '', cleaned_line)

                # Проверяем: минимум 2 разделителя | с текстом между ними = таблица
                pipe_count = cleaned_line.count('|')
                if pipe_count >= 2:
                    # Собираем все последовательные строки таблицы
                    table_lines = []
                    while i < len(lines) and '|' in lines[i]:
                        current_line = lines[i].strip()
                        # ←←← ПРОПУСКАЕМ строку-разделитель вида |---|---|
                        if all(c in '-|: ' for c in current_line) and '-' in current_line:
                            i += 1
                            continue

                        # ←←← СОХРАНЯЕМ формулы в плейсхолдерах ДО разбиения по |
                        line_content = lines[i]
                        formulas = []
                        def save_formula(match):
                            formulas.append(match.group(0))
                            return f"__FORMULA_{len(formulas)-1}__"

                        # Извлекаем формулы
                        line_content = re.sub(r'\$\$.*?\$\$', save_formula, line_content)
                        line_content = re.sub(r'\$[^$]*?\$', save_formula, line_content)

                        # Теперь безопасно разбиваем по | (внутри формул их уже нет)
                        cells = [cell.strip() for cell in line_content.split('|')]

                        # Убираем пустые ячейки по краям
                        if cells and cells[0] == '':
                            cells = cells[1:]
                        if cells and cells[-1] == '':
                            cells = cells[:-1]

                        # Восстанавливаем формулы в ячейках
                        for idx, cell in enumerate(cells):
                            for j, formula in enumerate(formulas):
                                cell = cell.replace(f"__FORMULA_{j}__", formula)
                            cells[idx] = cell

                        # Добавляем только если есть данные
                        if any(cell for cell in cells):
                            table_lines.append(cells)
                        i += 1
                    if table_lines:
                        slide["elements"].append({
                            "type": SlideElement.TABLE,
                            "content": table_lines
                        })
                    continue


            # Обычный текст: объединяем последовательные непустые строки в абзац
            text_lines = []
            while i < len(lines):
                current = lines[i].strip()
                # Прерываем при встрече нового элемента
                if (current.startswith('![') or
                    (current.startswith('$$') and current.endswith('$$')) or
                    ('|' in current) or
                    current.startswith('#')):
                    break

                if current:  # Только непустые строки
                    text_lines.append(lines[i].rstrip())  # Сохраняем оригинальные отступы для списков
                i += 1

            if text_lines:
                slide["elements"].append({
                    "type": SlideElement.TEXT,
                    "content": '\n'.join(text_lines).strip()
                })
            else:
                i += 1  # Пропускаем текущую строку если не попали ни в один случай

        slides.append(slide)

    return {
        "metadata": metadata,
        "slides": slides
    }
