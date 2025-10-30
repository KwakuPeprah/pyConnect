import json
import os

CONTACTS_FILE = 'contacts.json'

def load_contacts():
    #Safely loads contacts from a JSON file
    if not os.path.exists(CONTACTS_FILE): 
        return []
    try:
        with open(CONTACTS_FILE, 'r') as file:#opens the file in read mode
            return json.load(file)
    except json.JSONDecodeError:
        return []

def save_contacts(contacts):
    with open(CONTACTS_FILE, 'w') as file: #opens the file in write mode
        json.dump(contacts, file, indent=4)

def add_contact(name, phone, email):
    contacts = load_contacts()
    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)
    print(f"{name} added successfully.")

def list_contacts():
    contacts = load_contacts()
    if not contacts:
        print("No contacts found.")
        return
    for i, c in enumerate(contacts, 1):
        print(f"{i}. {c['name']} - {c['phone']} - {c['email']}")

def main():
    while True:
        print("\nPyConnect - CLI Contact Manager")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            name = input("Enter name: ")
            phone = input("Enter phone: ")
            email = input("Enter email: ")
            add_contact(name, phone, email)

        elif choice == '2':
            list_contacts()

        elif choice == '3':
            print("Goodbye!")
            break

        else:
            print("Invalid choice, try again.")
if __name__ == "__main__":
    main()
