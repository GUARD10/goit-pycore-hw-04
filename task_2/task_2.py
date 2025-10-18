def get_cats_info(path: str) -> list[dict]:
    cats_info = []
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                if not line.strip():
                    continue

                try:
                    cat_info_entry = _get_cat_into_dict(line)
                    cats_info.append(cat_info_entry)
                except (ValueError, IndexError) as ex:
                    print(f"Skipping line due to error: {ex} | line content: '{line.strip()}'")
                    continue

    except FileNotFoundError:
        raise FileNotFoundError(f'File not found: {path}')

    except Exception as ex:
        raise Exception(f'An unexpected error occurred: {ex}') from ex

    return cats_info

def _get_cat_into_dict(line: str) -> dict:
    cat_id, name, age = _line_parse(line)
    return {
        "id": cat_id,
        "name": name,
        "age": age
    }

def _line_parse(line: str) -> tuple[str, str, str]:
    clean_line = line.strip()
    if not clean_line:
        raise ValueError("Line is empty")

    parts = [part.strip() for part in clean_line.split(',')]

    if len(parts) != 3:
        raise ValueError("Line does not contain 'id', 'name' and 'age' separated by a comma")

    return tuple(parts)