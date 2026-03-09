# diagrams/__init__.py
"""
Единая точка входа для генератора диаграмм
Поиск ТОЛЬКО по имени из скобок (имя в формате ![диаграмма:...](имя))
"""
from .utils import get_theme_colors, clear_old_diagrams
from .hierarchy import create_hierarchy_diagram
from .hierarchy_ai_systems import create_hierarchy_ai_systems  # ← Новая диаграмма
from .system_spectrum import create_system_spectrum            # ← Новая диаграмма
from .flow import create_flow_diagram
from .comparison import create_comparison_chart
from .neural_network import create_neural_network_diagram, create_regression_plot
from .autoencoder import create_autoencoder_diagram
from .ae_vae_comparison import create_ae_vae_comparison
from .gan import create_gan_architecture
from .diffusion import create_diffusion_process
from .timeline import create_timeline_diagram
from .transformer import create_transformer_diagram
from .mamba import create_mamba_comparison
from .rl import create_rl_diagram
from .object_detection import create_object_detection
from .yolo_grid import create_yolo_grid
from .segmentation import create_segmentation_comparison
from .icons import create_topic_icons
from .generation_flow import create_generation_flow
from .minimal_nn import create_minimal_nn_corner
from .future_ai import create_future_ai_architecture
from .trends import create_trends_diagram
from .kan import create_kan_diagram
from .comparison_static_dynamic import create_comparison_static_dynamic
from .title_slide import create_title_ai_diagram


from pathlib import Path
import hashlib
import svgwrite
import traceback
import sys


_FIRST_GENERATION = True
DEFAULT_DIAGRAM_SIZE =  (760, 950)

try:
    # Новая библиотека для будущих диаграмм
    import svglayout
    HAS_SVGLAYOUT = True
except ImportError:
    HAS_SVGLAYOUT = False


# === РЕЕСТР ДИАГРАММ ПО ИМЕНИ (ключ = имя из скобок) ===
DIAGRAM_REGISTRY = {
    # Новые диаграммы для первого слайда
    'title_ai': create_title_ai_diagram,
    'hierarchy_ai_systems': create_hierarchy_ai_systems,
    'system_spectrum': create_system_spectrum,

    # Существующие диаграммы
    'hierarchy': create_hierarchy_diagram,
    'flow': create_flow_diagram,
    'comparison': create_comparison_chart,
    'neural_network': create_neural_network_diagram,
    'regression': create_regression_plot,
    'autoencoder': create_autoencoder_diagram,
    'ae_vae_comparison': create_ae_vae_comparison,
    'gan': create_gan_architecture,
    'diffusion': create_diffusion_process,
    'timeline': create_timeline_diagram,
    'transformer': create_transformer_diagram,
    'mamba': create_mamba_comparison,
    'rl': create_rl_diagram,
    'object_detection': create_object_detection,
    'yolo_grid': create_yolo_grid,
    'segmentation': create_segmentation_comparison,
    'icons': create_topic_icons,
    'generation_flow': create_generation_flow,
    'minimal_nn': create_minimal_nn_corner,
    'future_ai': create_future_ai_architecture,
    'trends': create_trends_diagram,
    'kan': create_kan_diagram,
    'comparison_static_dynamic': create_comparison_static_dynamic,
}

def _generate_filename(diagram_name: str, description: str, slide_id: int) -> str:
    """Генерация уникального имени файла"""
    unique_str = f"{diagram_name}_{description}_{slide_id}"
    file_hash = hashlib.md5(unique_str.encode('utf-8')).hexdigest()[:8]
    safe_name = diagram_name.replace(' ', '_').replace('-', '_').lower()[:20]
    return f"diagram_{safe_name}_{file_hash}.svg"

def _save_diagram(dwg, filepath: str) -> str:
    """Централизованное сохранение диаграммы"""
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    dwg.saveas(str(path))
    return str(path)

def generate_diagram(diagram_name: str, description: str = "",
                    width: int = 760, height: int = 950,
                    theme: str = "dark_blue_gradient", slide_id: int = None,
                    output_dir: str = "output/diagrams") -> str:
    """
    Генерация диаграммы ПО ИМЕНИ из скобок (имя в формате ![диаграмма:...](имя))

    Параметры:
        diagram_name: имя диаграммы из скобок (обязательно)
        description: описание для отладки и генерации имени файла (опционально)
        width/height: размеры диаграммы
        theme: цветовая схема
        slide_id: номер слайда для уникальности файлов
        output_dir: директория для сохранения

    Возвращает: путь к сохранённому SVG файлу
    """
    global _FIRST_GENERATION
    width, height = DEFAULT_DIAGRAM_SIZE

    if slide_id is None:
        raise ValueError("slide_id обязателен для уникальности файлов")

    # Безопасная очистка ТОЛЬКО при первом вызове
    if _FIRST_GENERATION:
        clear_old_diagrams(output_dir)
        _FIRST_GENERATION = False

    # === КЛЮЧЕВОЕ ИЗМЕНЕНИЕ: поиск ТОЛЬКО по имени из скобок ===
    diagram_name_clean = diagram_name.strip().lower()
    creator = DIAGRAM_REGISTRY.get(diagram_name_clean)

    # Обработка неизвестного имени
    if creator is None:
        print(f"⚠️  Не найдена диаграмма '{diagram_name_clean}' (слайд {slide_id})")
        print(f"    Доступные имена: {', '.join(sorted(DIAGRAM_REGISTRY.keys()))}")
        creator = create_neural_network_diagram  # дефолтная диаграмма


    # В блоке обработки ошибок (после строки "if creator is None:") заменить:
    try:
        dwg = creator(width, height, theme)
    except Exception as e:
        # ←←← КЛЮЧЕВОЕ ИЗМЕНЕНИЕ: вывод полного трейсбека
        print(f"\n❌ КРИТИЧЕСКАЯ ОШИБКА в диаграмме '{diagram_name_clean}' (слайд {slide_id}):", file=sys.stderr)
        print(f"   Описание: {description}", file=sys.stderr)
        traceback.print_exc()  # ← ВЫВОДИТ ПОЛНЫЙ СТЕК ВЫЗОВОВ
        print(f"   {'='*70}\n", file=sys.stderr)

        # Создаём заглушку
        dwg = svgwrite.Drawing(profile='full', size=(f'{width}px', f'{height}px'))
        dwg.add(dwg.rect(insert=(0, 0), size=(width, height), fill=get_theme_colors(theme)["background"]))
        dwg.add(dwg.text(f"Ошибка: {diagram_name_clean}", insert=(width/2, height/2),
                        text_anchor="middle", font_size="16px", fill="#ff6b6b"))

    # Сохранение
    filename = _generate_filename(diagram_name_clean, description, slide_id)
    filepath = Path(output_dir) / filename
    saved_path = _save_diagram(dwg, str(filepath))

    print(f"✅ Диаграмма '{diagram_name_clean}' → {filename} (слайд {slide_id})")
    return saved_path

def reset_generation_flag():
    """Сброс флага очистки для следующей генерации"""
    global _FIRST_GENERATION
    _FIRST_GENERATION = True
