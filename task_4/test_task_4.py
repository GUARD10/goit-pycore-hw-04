import pytest

from task_4.task_4_command_handlers import (
    add_contact,
    change_contact,
    show_phone,
    show_all,
    hello,
    exit_bot,
    help_command
)
from task_4.task_4_custom_exceptions import InvalidCommand, ExitBot

@pytest.fixture
def contacts():
    return {}


def test_hello():
    assert hello() == "How can I help you?"


def test_add_contact_success(contacts):
    result = add_contact(contacts, ["John", "12345"])
    assert result == "Contact added."
    assert contacts["John"] == "12345"


def test_add_contact_invalid_args(contacts):
    with pytest.raises(InvalidCommand):
        add_contact(contacts, ["OnlyName"])


def test_change_contact_success(contacts):
    add_contact(contacts, ["John", "11111"])
    result = change_contact(contacts, ["John", "99999"])
    assert result == "Contact updated."
    assert contacts["John"] == "99999"


def test_change_contact_not_found(contacts):
    result = change_contact(contacts, ["Alice", "123"])
    assert result == "Contact not found."


def test_change_contact_invalid_args(contacts):
    with pytest.raises(InvalidCommand):
        change_contact(contacts, ["OnlyName"])


def test_show_phone_success(contacts):
    add_contact(contacts, ["John", "12345"])
    result = show_phone(contacts, ["John"])
    assert result == "12345"


def test_show_phone_not_found(contacts):
    result = show_phone(contacts, ["Bob"])
    assert result == "Contact not found."


def test_show_phone_invalid_args(contacts):
    with pytest.raises(InvalidCommand):
        show_phone(contacts, ["Bob", "ExtraArg"])


def test_show_all_empty(contacts):
    result = show_all(contacts)
    assert result == "No contacts saved."


def test_show_all_multiple(contacts):
    add_contact(contacts, ["John", "12345"])
    add_contact(contacts, ["Alice", "67890"])
    result = show_all(contacts)
    assert "John: 12345" in result
    assert "Alice: 67890" in result

def test_help_command():
    commands = ["add: Add contact", "change: Change contact"]
    result = help_command(commands)
    assert "add:" in result
    assert "change:" in result

def test_exit_bot():
    with pytest.raises(ExitBot):
        exit_bot()

