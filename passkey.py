import hashlib
import json
import os

FILE = "passwords.json"

# Load existing data
def load_data():
    if not os.path.exists(FILE):
        return {}
    with open(FILE, "r") as f:
        return json.load(f)

# Save data
def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

# Hash password
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Add new password
def add_password():
    site = input("Enter website/app name: ").strip()
    username = input("Enter username/email: ").strip()
    password = input("Enter password: ").strip()

    data = load_data()
    data[site] = {
        "username": username,
        "password": hash_password(password)
    }

    save_data(data)
    print("✅ Password saved successfully!\n")

# View saved password
def view_password():
    site = input("Enter website/app name to retrieve: ").strip()
    data = load_data()

    if site in data:
        print(f"\n🔐 Site: {site}")
        print(f"👤 Username: {data[site]['username']}")
        print(f"🔑 Hashed Password: {data[site]['password']}\n")
    else:
        print("❌ No data found for this site.\n")

# Show all saved entries
def show_all():
    data = load_data()
    if not data:
        print("⚠️ No saved passwords.\n")
        return

    print("\n📁 Saved Accounts:")
    for site in data:
        print(f"- {site}")
    print()

# Main menu
def main():
    while True:
        print("==== Password Manager ====")
        print("1. Add Password")
        print("2. View Password")
        print("3. Show All Sites")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_password()
        elif choice == "2":
            view_password()
        elif choice == "3":
            show_all()
        elif choice == "4":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()