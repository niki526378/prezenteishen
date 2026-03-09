import os

def collect_files(output_filename="project_bundle6.txt"):
    ignore_dirs = {'.git', '__pycache__', 'venv', '.venv', '.idea', '.vscode'}
    root_dir = os.getcwd()

    # 1. Сначала находим самый свежий .md файл
    latest_md_path = None
    latest_md_time = 0

    for root, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in dirs if d not in ignore_dirs]
        for file in files:
            if file.endswith('.md'):
                full_path = os.path.join(root, file)
                mtime = os.path.getmtime(full_path)
                if mtime > latest_md_time:
                    latest_md_time = mtime
                    latest_md_path = full_path

    # 2. Основной цикл записи
    with open(output_filename, 'w', encoding='utf-8') as outfile:
        for root, dirs, files in os.walk(root_dir):
            dirs[:] = [d for d in dirs if d not in ignore_dirs]

            for file in files:
                file_path = os.path.join(root, file)

                # Условия добавления:
                # - Всегда добавляем .py
                # - Добавляем .md ТОЛЬКО если это тот самый найденный свежий файл
                is_py = file.endswith('.py')
                is_latest_md = (file_path == latest_md_path)

                if (is_py or is_latest_md) and file != output_filename and file != os.path.basename(__file__):

                    relative_path = os.path.relpath(file_path, root_dir)

                    outfile.write(f"\n{'#'*80}\n")
                    outfile.write(f"### LOCATION: {relative_path}\n")
                    outfile.write(f"{'#'*80}\n\n")

                    try:
                        with open(file_path, 'r', encoding='utf-8') as infile:
                            outfile.write(infile.read())
                    except Exception as e:
                        outfile.write(f"!! [ERROR READING FILE {relative_path}]: {e} !!\n")

                    outfile.write("\n\n")

    print(f"Сборка завершена! Добавлен 1 свежий MD и все PY. Файл: {output_filename}")

if __name__ == "__main__":
    collect_files()

