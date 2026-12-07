import json
import os

# The JSON file stores contacts permanently.
FILE_NAME = "contacts.json"


def load_contacts():
    """Load contacts from the JSON file. Return an empty list if missing/broken."""
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            contacts = json.load(file)

        # Make sure the file contains a list.
        if isinstance(contacts, list):
            return contacts

        print("Warning: contacts.json has an invalid format. Starting with an empty book.")
        return []

    except (json.JSONDecodeError, OSError):
        print("Warning: contacts.json is missing or damaged. Starting with an empty book.")
        return []


def save_contacts(contacts):
    """Save the contact list to the JSON file."""
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(contacts, file, indent=4)
        return True
    except OSError:
        print("Error: Could not save contacts.")
        return False


def show_contact(contact, number):
    print(f"\n{number}. Name : {contact['name']}")
    print(f"   Phone: {contact['phone']}")
    print(f"   Email: {contact['email']}")


def list_contacts(contacts):
    if not contacts:
        print("\nYour contact book is empty.")
        return

    print("\n========== ALL CONTACTS ==========")
    for number, contact in enumerate(contacts, start=1):
        show_contact(contact, number)


def add_contact(contacts):
    print("\n========== ADD CONTACT ==========")
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()

    if not name or not phone or not email:
        print("All fields are required. Contact was not added.")
        return

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email
    })

    if save_contacts(contacts):
        print("Contact added successfully!")


def search_contacts(contacts):
    print("\n========== SEARCH CONTACT ==========")
    search_name = input("Enter all or part of the name: ").strip().lower()

    if not search_name:
        print("Please enter a name to search.")
        return

    matches = [
        contact for contact in contacts
        if search_name in contact["name"].lower()
    ]

    if not matches:
        print("No matching contacts found.")
        return

    print(f"\nFound {len(matches)} matching contact(s):")
    for number, contact in enumerate(matches, start=1):
        show_contact(contact, number)


def choose_contact(contacts, action):
    """Ask the user to select a contact by its displayed number."""
    if not contacts:
        print("\nYour contact book is empty.")
        return None

    list_contacts(contacts)

    try:
        number = int(input(f"\nEnter the contact number to {action}: "))
        if 1 <= number <= len(contacts):
            return number - 1
        print("Invalid contact number.")
    except ValueError:
        print("Please enter a valid number.")

    return None


def edit_contact(contacts):
    print("\n========== EDIT CONTACT ==========")
    index = choose_contact(contacts, "edit")

    if index is None:
        return

    contact = contacts[index]
    print("Press Enter to keep the current value.")

    name = input(f"Name [{contact['name']}]: ").strip()
    phone = input(f"Phone [{contact['phone']}]: ").strip()
    email = input(f"Email [{contact['email']}]: ").strip()

    if name:
        contact["name"] = name
    if phone:
        contact["phone"] = phone
    if email:
        contact["email"] = email

    if save_contacts(contacts):
        print("Contact updated successfully!")


def delete_contact(contacts):
    print("\n========== DELETE CONTACT ==========")
    index = choose_contact(contacts, "delete")

    if index is None:
        return

    contact = contacts[index]
    confirm = input(f"Delete {contact['name']}? (y/n): ").strip().lower()

    if confirm == "y":
        removed_contact = contacts.pop(index)
        if save_contacts(contacts):
            print(f"{removed_contact['name']} was deleted.")
    else:
        print("Delete cancelled.")


def main():
    contacts = load_contacts()

    while True:
        print("\n===================================")
        print("           CONTACT BOOK")
        print("===================================")
        print("1. Add contact")
        print("2. List all contacts")
        print("3. Search contact")
        print("4. Edit contact")
        print("5. Delete contact")
        print("6. Exit")
        print("===================================")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            list_contacts(contacts)
        elif choice == "3":
            search_contacts(contacts)
        elif choice == "4":
            edit_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Thank you for using Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
