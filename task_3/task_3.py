import sys
from pathlib import Path
from colorama import init, Fore, Style

init(autoreset=True)

IGNORED_ITEMS = {'.venv', 'venv', '.pytest_cache', '__pycache__', '.git', '.idea', '.vscode'} # Added ignore items to hide common virtual env and IDE folders. In the future, I think it could be replaced by logic which get these names from .gitignore file if exists.

def main():
    if len(sys.argv) != 2:
        raise SystemExit(f'Usage: {sys.argv[0]} <directory>')

    root_path_str = sys.argv[1]
    root_path = Path(root_path_str)

    if not root_path.exists():
        raise SystemExit(f'Directory not found: {root_path_str}')

    if not root_path.is_dir():
        raise SystemExit(f"Path '{root_path_str}' is not directory")

    print(f"{Fore.CYAN}{Style.BRIGHT}📦 {root_path.resolve().name}")
    display_directory_structure(root_path)

def display_directory_structure(directory_path: Path, prefix: str = ''):
    try:
        items = sorted(_get_filtered_directory_path_items(directory_path))
        pointers = ['┣━━ ' for _ in range(len(items) - 1)] + ['┗━━ ']
    except PermissionError:
        print(f"{prefix}{Fore.RED} L Access denied to directory: {directory_path.name}")
        return
    except FileNotFoundError:
        print(f"{prefix}{Fore.RED} L Directory not found: {directory_path}")
        return

    for pointer, item in zip(pointers, items):
        _display_directory_section(pointer, item, prefix)

def _display_directory_section(pointer: str, item: Path, prefix: str):
    if item.is_dir():
        print(f"{prefix}{pointer}{Fore.BLUE}{Style.BRIGHT}{item.name}")
        extension = '┃   ' if pointer == '┣━━ ' else '    '
        display_directory_structure(item, prefix + extension)
    else:
        print(f"{prefix}{pointer}{Fore.GREEN}{item.name}")

def _get_filtered_directory_path_items(directory_path: Path) -> list[Path]:
    return [directory_path_item for directory_path_item in directory_path.iterdir() if directory_path_item.name not in IGNORED_ITEMS]

if __name__ == "__main__":
    main()