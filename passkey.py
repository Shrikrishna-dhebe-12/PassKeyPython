import hashlib
import json
import os
from getpass import getpass

FILE = "passwords.json"


def load_data():
    if not os.path.isfile(FILE):
        return {}

    with open(
        FILE,
        "r",
        encoding="utf-8"
    ) as file:
        return json.load(file)


def save_data(data):
    with open(
        FILE,
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            data,
            file,
            indent=4
        )


def hash_password(password):
    return hashlib.sha256(
        password.encode()
    ).hexdigest()


def add_password():
    site = input(
        "Enter website/app name: "
    ).strip().lower()

    username = input(
        "Enter username/email: "
    ).strip()

    password = getpass(
        "Enter password: "
    ).strip()

    if not all(
        (site, username, password)
    ):
        print(
            "\n❌ All fields are required.\n"
        )
        return

    data = load_data()

    data[site] = {
        "username": username,
        "password": hash_password(password)
    }

    save_data(data)

    print(
        "\n✅ Password saved successfully!\n"
    )


def view_password():
    site = input(
        "Enter website/app name: "
    ).strip().lower()

    data = load_data()

    info = data.get(site)

    if not info:
        print(
            "\n❌ No data found for this site.\n"
        )
        return

    print(f"\n🔐 Site: {site}")
    print(
        f"👤 Username: {info['username']}"
    )
    print(
        f"🔑 Hashed Password: {info['password']}\n"
    )


def show_all():
    data = load_data()

    if not data:
        print(
            "\n⚠️ No saved passwords.\n"
        )
        return

    print("\n📁 Saved Accounts:\n")

    for site in sorted(data):
        print(f"• {site}")

    print()


def delete_password():
    site = input(
        "Enter website/app name: "
    ).strip().lower()

    data = load_data()

    if site not in data:
        print(
            "\n❌ Site not found.\n"
        )
        return

    del data[site]

    save_data(data)

    print(
        "\n✅ Password deleted successfully!\n"
    )


def main():
    actions = {
        "1": add_password,
        "2": view_password,
        "3": show_all,
        "4": delete_password
    }

    while True:
        print("==== Password Manager ====")
        print("1. Add Password")
        print("2. View Password")
        print("3. Show All Sites")
        print("4. Delete Password")
        print("5. Exit")

        choice = input(
            "\nChoose an option: "
        ).strip()

        if choice == "5":
            print(
                "\n👋 Exiting... Goodbye!"
            )
            break

        actions.get(
            choice,
            lambda: print(
                "\n❌ Invalid choice.\n"
            )
        )()


if __name__ == "__main__":
    main()
