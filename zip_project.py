import os
import zipfile

def zip_py_md_files(project_path, output_zip):
    # Создаем zip-архив для записи
    with zipfile.ZipFile(output_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
        # Рекурсивно обходим все папки и файлы
        for root, dirs, files in os.walk(project_path):
            # Пропускаем служебные папки PyCharm и виртуальное окружение
            if '.idea' in root or 'venv' in root or '__pycache__' in root:
                continue

            for file in files:
                # Фильтруем только нужные расширения
                if file.endswith('.py') or file.endswith('.md'):
                    file_path = os.path.join(root, file)
                    # Вычисляем относительный путь, чтобы сохранить структуру внутри архива
                    arcname = os.path.relpath(file_path, project_path)
                    zipf.write(file_path, arcname)
                    print(f"Добавлен: {arcname}")

# Укажите путь к вашему проекту и название итогового архива
project_dir = '.'  # Текущая папка проекта
archive_name = 'project_backup2.zip'

zip_py_md_files(project_dir, archive_name)
print(f"\nГотово! Архив сохранен как {archive_name}")
