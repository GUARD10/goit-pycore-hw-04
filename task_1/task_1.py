def total_salary(path: str) -> tuple[int, float]:
    total_sum = 0
    developer_count = 0

    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                try:
                    name, salary = _line_parse(line)

                    total_sum += salary
                    developer_count += 1
                except (ValueError, IndexError) as ex:
                    print(f'Skipping line due to error: {ex} | line content: {line.strip()}')
                    continue
    except FileNotFoundError:
        raise FileNotFoundError(f'File not found: {path}')
    except Exception as ex:
        raise Exception(f'An unexpected error occurred: {ex}') from ex

    average_salary = total_sum / developer_count if developer_count > 0 else 0

    return total_sum, average_salary


def _line_parse(line: str) -> tuple[str, int]:
    clean_line = line.strip()
    if not clean_line:
        raise ValueError("Line is empty")

    parts = [part.strip() for part in clean_line.split(',')]

    if len(parts) != 2:
        raise ValueError("Line does not contain 'name' and 'salary' separated by a comma")

    name, salary_str = parts
    salary = int(salary_str)
    return name, salary