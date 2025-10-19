from task_4.task_4_command_handlers import hello, add_contact, change_contact, show_phone, show_all, help_command, exit_bot
from task_4.task_4_custom_exceptions import ExitBot, InvalidCommand

COMMANDS = {
    'hello': {'handler': hello, 'argument_count': 0, 'description': 'Greet the bot'},
    'add': {'handler': add_contact, 'argument_count': 2, 'description': 'Add a new contact: add [name] [phone]'},
    'change': {'handler': change_contact, 'argument_count': 2, 'description': "Change a contact's phone: change [name] [new_phone]"},
    'phone': {'handler': show_phone, 'argument_count': 2, 'description': "Show a contact's phone: phone [name]"},
    'all': {'handler': show_all, 'argument_count': 1, 'description': 'Show all contacts'},
    'help': {'handler': help_command, 'argument_count': 0, 'description': 'Show this help message'},
    'exit': {'handler': exit_bot, 'argument_count': 0, 'description': 'Exit the program'},
    'close': {'handler': exit_bot, 'argument_count': 0, 'description': 'Exit the program'}
}

def main():
    contacts = {}

    print('Welcome to the assistant bot!')

    while True:
        try:
            user_input = input('Enter a command: ')

            if not user_input:
                continue

            print(_handle_user_input(user_input, contacts))

        except InvalidCommand as ic:
            print(ic)
            continue
        except ExitBot as eb:
            print(eb)
            break
        except Exception as ex:
            print(f'An error occurred: {ex}. Please try again.')
            break

def parse_input(user_input: str) -> tuple[str, list]:
    command, *arguments = user_input.split()
    command = command.strip().lower()

    return command, *arguments

def _handle_user_input(user_input: str, contacts: dict) -> str:
    command, *arguments = parse_input(user_input)

    if command in COMMANDS:
        handler = COMMANDS[command]['handler']

        if command == 'help':
            command_descriptions = []
            for command, body in COMMANDS.items():
                command_descriptions.append(f"{command}: {body['description']}")

            return handler(command_descriptions)

        handler_argument_count = COMMANDS[command]['argument_count']

        if handler_argument_count == 2:
            return handler(contacts, arguments)

        if handler_argument_count == 1:
            return handler(contacts)

        return handler()

    raise InvalidCommand('Invalid command')

if __name__ == "__main__":
    main()
