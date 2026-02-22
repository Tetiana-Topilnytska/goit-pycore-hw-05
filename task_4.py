from typing import Dict, List, Tuple, Callable


def input_error(func: Callable[..., str]) -> Callable[..., str]:
    """
    Decorator for handling user input errors.

    Catches IndexError, ValueError and KeyError and returns
    user-friendly messages instead of stopping the program.
    """

    def inner(*args, **kwargs) -> str:
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except IndexError:
            return "Enter the argument for the command."
        except KeyError:
            return "Enter user name."

    return inner


def parse_input(user_input: str) -> Tuple[str, List[str]]:
    """
    Parse user input into command and arguments.

    Splits the input string by spaces.
    Returns command in lowercase and list of arguments.

    Example:
        "add John 123" → ("add", ["John", "123"])
    """
    parts: List[str] = user_input.strip().split()
    if not parts:
        return "", []

    command: str = parts[0].lower()
    args: List[str] = parts[1:]
    return command, args


@input_error
def add_contact(args: List[str], contacts: Dict[str, str]) -> str:
    """
    Add a new contact to the contacts dictionary.

    Expected format:
        add <name> <phone>

    Returns status message.
    """
    name, phone = args
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args: List[str], contacts: Dict[str, str]) -> str:
    """
    Change phone number for existing contact.

    Expected format:
        change <name> <new_phone>
    """
    name, new_phone = args

    if name not in contacts:
        raise KeyError

    contacts[name] = new_phone
    return "Contact updated."


@input_error
def show_phone(args: List[str], contacts: Dict[str, str]) -> str:
    """
    Show phone number for a given contact.

    Expected format:
        phone <name>
    """
    name: str = args[0]

    if name not in contacts:
        raise KeyError

    return contacts[name]


@input_error
def show_all(args: List[str], contacts: Dict[str, str]) -> str:
    """Show all saved contacts."""
    if not contacts:
        return "No contacts saved."

    lines: List[str] = []
    for name, phone in contacts.items():
        lines.append(f"{name}: {phone}")
    return "\n".join(lines)


def main() -> None:
    contacts: Dict[str, str] = {}

    print("Welcome to the assistant bot!")
    while True:
        user_input: str = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in ("close", "exit"):
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, contacts))

        elif command == "change":
            print(change_contact(args, contacts))

        elif command == "phone":
            print(show_phone(args, contacts))

        elif command == "all":
            print(show_all(args, contacts))

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()