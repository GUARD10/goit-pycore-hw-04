import pytest
from .task_1 import total_salary, _line_parse

# --- _line_parse tests ---

@pytest.mark.parametrize(
    "line, expected_result",
    [
        ("Alex Korp,3000", ("Alex Korp", 3000)),
        ("  Nikita Borisenko , 2000  ", ("Nikita Borisenko", 2000)),
        ("Sitarama Raju,1000\n", ("Sitarama Raju", 1000)),
    ]
)

def test_line_parse_success(line, expected_result):
    assert _line_parse(line) == expected_result

@pytest.mark.parametrize(
    "line, expected_exception",
    [
        ("Alex Korp3000", ValueError),
        ("Nikita Borisenko,two thousand", ValueError),
        ("", ValueError),
        ("   \n", ValueError),
        ("Just a name,", ValueError),
    ]
)

def test_line_parse_failure(line, expected_exception):
    with pytest.raises(expected_exception):
        _line_parse(line)


# --- total_salary tests ---

@pytest.mark.parametrize(
    "file_content, expected_result",
    [
        # Стандартний випадок
        ("Alex Korp,3000\nNikita Borisenko,2000\nSitarama Raju,1000", (6000, 2000.0)),

        # Файл з коректними та пошкодженими даними
        ("John Doe,5000\nJane Smith,invalid\nPeter Jones,4000\nNoComma\n\n", (9000, 4500.0)),

        # Порожній файл
        ("", (0, 0)),

        # Файл лише з некоректними даними
        ("line without comma\nanother,not_a_number\n", (0, 0)),
    ]
)

def test_total_salary_parametrized(tmp_path, file_content, expected_result):
    file_path = tmp_path / "salaries.txt"
    file_path.write_text(file_content, encoding='utf-8')

    assert total_salary(file_path) == expected_result


def test_total_salary_file_not_found():
    with pytest.raises(FileNotFoundError):
        total_salary("non_existent_file.txt")