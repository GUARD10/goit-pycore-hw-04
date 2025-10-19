from task_4.task_4_custom_exceptions import ExitBot, InvalidCommand

def add_contact(contacts: dict, arguments: list) -> str:
    if len(arguments) != 2:
        _throw_invalid_command("Invalid command. Usage: add [name] [phone]")

    name, phone = arguments
    contacts[name] = phone
    return "Contact added."

def change_contact(contacts: dict, arguments: list) -> str:
    if len(arguments) != 2:
        _throw_invalid_command("Invalid command. Usage: change [name] [new_phone]")

    name, new_phone = arguments
    if name in contacts:
        contacts[name] = new_phone
        return "Contact updated."
    else:
        return "Contact not found."

def show_phone(contacts: dict, arguments: list) -> str:
    if len(arguments) != 1:
        _throw_invalid_command("Invalid command. Usage: phone [name]")

    name = arguments[0]
    if name in contacts:
        return contacts[name]
    else:
        return "Contact not found."

def show_all(contacts: dict) -> str:
    if not contacts:
        return "No contacts saved."

    return "\n".join([f"{name}: {phone}" for name, phone in contacts.items()])

def hello() -> str:
    return "How can I help you?"

def help_command(command_list: list[str]) -> str:
    return "Available commands:\n".join([f" -{command}" for command in command_list])

def exit_bot() -> None:
    raise ExitBot("Good bye!")

def _throw_invalid_command(message:str) -> None:
    raise InvalidCommand(message)
