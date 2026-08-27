def parse_input(command):
    command, *args = command.split()
    command = command.strip().lower()
    return command, args


def add_contact(args, contacts):
    name = args[0]
    phone = args[1]
    contacts[name] = phone
    return "Contact added: " + name


def change_contact(args, contacts):
    name = args[0]
    new_phone = args[1]

    if name in contacts:
        contacts[name] = new_phone
        return "Contact changed: " + name

    return "Contact not found."


def show_phone(name, contacts):
    if name in contacts:
        return contacts[name]

    return "Contact not found."


def show_all(contacts):
    result = ""

    for name, phone in contacts.items():
        result += name + ": " + phone + "\n"

    return result


def main():
    contacts = {}

    while True:
        print("Enter a command please:")
        user_input = input()

        command, args = parse_input(user_input)

        if command in ["exit", "quit", "close"]:
            print("Goodbye!")
            break

        elif command == "hello":
            print("Hello can I help you?")

        elif command == "add":
            print(add_contact(args, contacts))

        elif command == "change":
            print(change_contact(args, contacts))

        elif command == "phone":
            print(show_phone(args[0], contacts))

        elif command == "all":
            print(show_all(contacts))

        else:
            print("Invalid command")


if __name__ == "__main__":
    main()