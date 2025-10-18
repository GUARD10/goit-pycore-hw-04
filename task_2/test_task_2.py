import pytest
from .task_2 import get_cats_info, _line_parse

# --- _line_parse tests---

@pytest.mark.parametrize(
    "line, expected_result",
    [
        # Стандартний випадок
        ("60b90c1c13067a15887e1ae1,Tayson,3", ("60b90c1c13067a15887e1ae1", "Tayson", "3")),
        # Перевірка обрізання зайвих пробілів
        ("  60b90c2413067a15887e1ae2 , Vika , 1  ", ("60b90c2413067a15887e1ae2", "Vika", "1")),
        # Перевірка обробки символу нового рядка
        ("60b90c2e13067a15887e1ae3,Barsik,2\n", ("60b90c2e13067a15887e1ae3", "Barsik", "2")),
    ]
)
def test_line_parse_success(line, expected_result):
    assert _line_parse(line) == expected_result

@pytest.mark.parametrize(
    "line, expected_exception",
    [
        ("60b90c1c13067a15887e1ae1,Tayson", ValueError),  # Недостатньо частин
        ("id,name,age,extra", ValueError),                # Забагато частин
        ("", ValueError),                                 # Порожній рядок
        ("   \n", ValueError),                           # Рядок з пробілів
    ]
)
def test_line_parse_failure(line, expected_exception):
    with pytest.raises(expected_exception):
        _line_parse(line)

# --- get_cats_info tests ---

@pytest.mark.parametrize(
    "file_content, expected_result",
    [
        (
            "60b90c1c13067a15887e1ae1,Tayson,3\n60b90c2413067a15887e1ae2,Vika,1",
            [
                {"id": "60b90c1c13067a15887e1ae1", "name": "Tayson", "age": "3"},
                {"id": "60b90c2413067a15887e1ae2", "name": "Vika", "age": "1"},
            ]
        ),
        (
            "60b90c3b13067a15887e1ae4,Simon,12\n\nincorrect,line\n60b90c4613067a15887e1ae5,Tessi,5",
            [
                {"id": "60b90c3b13067a15887e1ae4", "name": "Simon", "age": "12"},
                {"id": "60b90c4613067a15887e1ae5", "name": "Tessi", "age": "5"},
            ]
        ),
        ("", []),
        ("id1,name1\nid2,name2,age2,extra", []),
    ]
)
def test_get_cats_info(tmp_path, file_content, expected_result):
    file_path = tmp_path / "cats.txt"
    file_path.write_text(file_content, encoding='utf-8')

    assert get_cats_info(file_path) == expected_result

def test_get_cats_info_file_not_found():
    with pytest.raises(FileNotFoundError):
        get_cats_info("path/that/does/not/exist/cats.txt")