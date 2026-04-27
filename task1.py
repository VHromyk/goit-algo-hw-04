from pathlib import Path
import shutil


def copy_files(in_dir: Path, output_dir: Path):
    try:
        for item in in_dir.iterdir():
            try:
                if item.is_file():
                    ext = item.suffix[1:] or "no_ext"

                    target_folder = output_dir / ext
                    target_folder.mkdir(parents=True, exist_ok=True)

                    target_path = target_folder / item.name

                    shutil.copy(item, target_path)

                    print(f"{item} -> {target_path}")

                elif item.is_dir():
                    copy_files(item, output_dir)

            except Exception as e:
                print(f"Помилка з елементом {item}: {e}")

    except Exception as e:
        print(f"Помилка при читанні директорії {in_dir}: {e}")
