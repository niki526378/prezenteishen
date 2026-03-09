#!/usr/bin/env python3
"""
ОРКЕСТРАТОР ГЕНЕРАЦИИ ПРЕЗЕНТАЦИИ
ТОЛЬКО координация модулей, НИКАКОЙ логики рендеринга
"""
import sys
import subprocess
from pathlib import Path
from markdown_parser import parse_markdown
from blocks import create_presentation_html

def count_formulas(md_path: str, slides: list):
    """
    Простой и надёжный подсчёт формул без ручного разбиения файла
    ←←← БЕЗ ОШИБОК РАЗБИЕНИЯ НА СЛАЙДЫ
    """
    import re

    # 1. Общее количество формул в исходном файле
    with open(md_path, 'r', encoding='utf-8') as f:
        md_content = f.read()

    # Считаем ТОЛЬКО формулы вне комментариев и метаданных
    md_block = re.findall(r'(?<!\\)\$\$(.*?)\$\$(?<!\\)', md_content, re.DOTALL)
    md_inline = re.findall(r'(?<![$\\])\$(?!\$)(.*?)(?<![$\\])\$(?!\$)', md_content)
    md_total = len(md_block) + len(md_inline)

    # 2. Подсчёт формул по распарсенным слайдам
    slide_formulas = []  # (номер_слайда, количество_формул)
    total_parsed = 0

    for idx, slide in enumerate(slides, 1):
        count = 0

        for elem in slide.get("elements", []):
            if elem["type"] == "formula":
                count += 1
            elif elem["type"] == "text":
                count += len(re.findall(r'(?<![$\\])\$(?!\$)(.*?)(?<![$\\])\$(?!\$)', elem["content"]))
            elif elem["type"] == "table":
                for row in elem.get("content", []):
                    for cell in row:
                        cell_str = str(cell)
                        count += len(re.findall(r'(?<!\\)\$\$(.*?)\$\$(?<!\\)', cell_str, re.DOTALL))
                        count += len(re.findall(r'(?<![$\\])\$(?!\$)(.*?)(?<![$\\])\$(?!\$)', cell_str))

        if count > 0:
            slide_formulas.append((idx, count))
        total_parsed += count

    # 3. Вывод статистики
    print("\n" + "=" * 70)
    print("📊 СТАТИСТИКА ФОРМУЛ")
    print("=" * 70)
    print(f"В исходном файле: {md_total} формул")
    print(f"Распознано парсером: {total_parsed} формул")
    print("=" * 70)

    if slide_formulas:
        print("\nФормулы по слайдам (только слайды с формулами):")
        for slide_num, count in slide_formulas:
            print(f"  • Слайд {slide_num:2d}: {count} формула(ы)")
    else:
        print("\n⚠️  НИ ОДНОЙ ФОРМУЛЫ НЕ РАСПОЗНАНО!")

    # 4. Сравнение
    if md_total == total_parsed:
        print("\n✅ Все формулы корректно распознаны!")
        return True
    else:
        diff = md_total - total_parsed
        print(f"\n⚠️  ВНИМАНИЕ: расхождение в {abs(diff)} формула(ы)!")
        print(f"   Ожидалось: {md_total}, распознано: {total_parsed}")

        # Подсказка для отладки
        if diff > 0:
            print("\n🔍 Возможные причины:")
            print("   1. Формулы с символом | внутри $...$ (например: $q(\\mathbf{z}\\|\\mathbf{x})$)")
            print("      → Замените \\| на \\mid: $q(\\mathbf{z} \\mid \\mathbf{x})$")
            print("   2. Формулы в таблицах с вертикальными чертами в ячейках")
            print("      → Убедитесь, что | внутри формул не путается с разделителями таблицы")
            print("\n💡 Совет: проверьте слайды с таблицами (особенно слайды 2, 13, 16, 21)")
        return False

def save_html(content: str, output_path: str):
    """Сохранение HTML в файл"""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"✅ HTML сохранен: {output_path}")
    return str(path)

def convert_to_pdf(html_path: str, pdf_path: str):
    """Конвертация HTML в PDF через Chromium с ожиданием загрузки KaTeX"""
    # Поиск браузера
    chrome_path = None
    for candidate in ["chromium", "chromium-browser", "google-chrome", "google-chrome-stable"]:
        try:
            subprocess.run([candidate, "--version"], capture_output=True, check=True)
            chrome_path = candidate
            break
        except FileNotFoundError:
            continue

    if not chrome_path:
        print("❌ Chromium/Chrome не найден. Установите:", file=sys.stderr)
        print("   sudo apt install chromium-browser", file=sys.stderr)
        sys.exit(1)

    # ←←← УВЕЛИЧЕНО время ожидания для гарантированной загрузки скриптов
    print("🖨️  Конвертация в PDF через Chromium...")
    subprocess.run([
        chrome_path,
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--virtual-time-budget=10000",  # ← Ждём 10 секунд для загрузки ВСЕГО
        "--run-all-compositor-stages-before-draw",
        "--print-to-pdf-no-header",
        f"--print-to-pdf={pdf_path}",
        html_path
    ], check=True, capture_output=True)

    print(f"✅ PDF сохранен: {pdf_path}")

def main():
    print("=" * 70)
    print("🚀 Генератор презентаций")
    print("=" * 70)

    # 1. Парсинг контента (тема считывается из файла)
    print("\n1️⃣  Парсинг Markdown...")
    content = parse_markdown("content/presentation1.md")

    # ←←← ДОБАВЛЕНА СТАТИСТИКА ФОРМУЛ
    count_formulas("content/presentation1.md", content["slides"])


    # ←←← ИСПРАВЛЕНО: считываем тему из метаданных
    theme = content["metadata"].get("theme", "dark_blue")
    print(f"   ✅ Загружено {content['metadata']['slide_count']} слайдов")
    print(f"   🎨 Тема: {theme}")

    # 2. Генерация полного HTML через блоки (инлайн рендеринг)
    print("\n2️⃣  Генерация визуальных элементов...")
    html_content = create_presentation_html(content["slides"], theme=theme)

    # 3. Сохранение HTML
    html_path = save_html(html_content, "output/presentation.html")

    # 4. Конвертация в PDF
    print("\n3️⃣  Конвертация в финальный PDF...")
    pdf_path = "output/presentation.pdf"
    convert_to_pdf(html_path, pdf_path)

    # 5. Очистка временных файлов диаграмм
    import shutil
    shutil.rmtree("output/temp_diagrams", ignore_errors=True)

    # Итоги
    print("\n" + "=" * 70)
    print("✅ ГЕНЕРАЦИЯ ЗАВЕРШЕНА")
    print("=" * 70)
    print(f"\n📁 Результаты:")
    print(f"   • output/presentation.html")
    print(f"   • output/presentation.pdf")
    print("=" * 70)


main()
# Парсинг Markdown
