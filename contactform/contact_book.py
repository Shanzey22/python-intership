import os

CONTACT_FILE = "contacts.txt"

def add_contact():
    name = input("Enter Name: ").strip()
    phone = input("Enter Phone Number: ").strip()
    email = input("Enter Email: ").strip()

    with open(CONTACT_FILE, "a") as file:
        file.write(f"{name},{phone},{email}\n")

    print(f"\nContact for {name} added successfully!\n")


def view_contacts():
    if not os.path.exists(CONTACT_FILE) or os.path.getsize(CONTACT_FILE) == 0:
        print("\nNo contacts found.\n")
        return

    print("\nAll Contacts:\n" + "-"*30)
    with open(CONTACT_FILE, "r") as file:
        for line in file:
            name, phone, email = line.strip().split(",")
            print(f"Name: {name}\nPhone: {phone}\nEmail: {email}\n" + "-"*30)


def search_contact():
    search_name = input("Enter name to search: ").strip().lower()

    found = False
    with open(CONTACT_FILE, "r") as file:
        for line in file:
            name, phone, email = line.strip().split(",")
            if search_name in name.lower():
                print(f"\nFound Contact:\nName: {name}\nPhone: {phone}\nEmail: {email}\n")
                found = True

    if not found:
        print(f"\nNo contact found with name containing '{search_name}'\n")


def main():
    while True:
        print("\n====== Contact Book Menu ======")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            print("\nThank you for using Contact Book. Goodbye!\n")
            break
        else:
            print("\nInvalid choice. Please try again.\n")


if __name__ == "__main__":
    main()
