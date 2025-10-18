import pytest
import sys
import re
from pathlib import Path

from .task_3 import main, display_directory_structure

def strip_ansi_codes(text: str) -> str:
    return re.sub(r'\x1b\[.*?m', '', text)

# --- Main tests ---

def test_display_directory_structure_basic(tmp_path: Path, capsys):

    (tmp_path / "subdir1").mkdir()
    (tmp_path / "file1.txt").touch()
    (tmp_path / "subdir2").mkdir()
    (tmp_path / "subdir2" / "file2.log").touch()

    display_directory_structure(tmp_path)
    captured = capsys.readouterr()
    clean_output = strip_ansi_codes(captured.out)

    expected_output = (
        "┣━━ file1.txt\n"
        "┣━━ subdir1\n"
        "┗━━ subdir2\n"
        "    ┗━━ file2.log\n"
    )

    assert clean_output.strip() == expected_output.strip()


def test_display_directory_structure_ignores_items(tmp_path: Path, capsys):
    (tmp_path / ".venv").mkdir()
    (tmp_path / "project_file.py").touch()
    (tmp_path / "__pycache__").mkdir()
    (tmp_path / ".git").mkdir()

    display_directory_structure(tmp_path)
    captured = capsys.readouterr()
    clean_output = strip_ansi_codes(captured.out)

    assert ".venv" not in clean_output
    assert "__pycache__" not in clean_output
    assert ".git" not in clean_output

    assert "project_file.py" in clean_output


# --- Exceptions tests ---

@pytest.mark.parametrize(
    "argv, expected_error_msg",
    [
        (["task_3.py"], "Usage:"),
        (["task_3.py", "non_existent_directory"], "Directory not found:"),
        (["task_3.py", "test_file.txt"], "is not directory"),
    ]
)
def test_main_error_handling(monkeypatch, tmp_path: Path, argv, expected_error_msg):
    if "test_file.txt" in argv:
        (tmp_path / "test_file.txt").touch()
        # Замінюємо placeholder на реальний шлях
        argv[1] = str(tmp_path / "test_file.txt")

    monkeypatch.setattr(sys, "argv", argv)

    with pytest.raises(SystemExit) as e:
        main()

    assert e.value.code != 0
    assert expected_error_msg in str(e.value)