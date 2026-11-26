from contact import Contact
from business_contact import BusinessContact
from phone_book import PhoneBook


def display_menu():
    print("\n=== Phone Book ===")
    print("1. Add contact")
    print("2. Remove contact")
    print("3. Update contact")
    print("4. Search contact")
    print("5. Display all contacts")
    print("6. Total contacts")
    print("7. Exit")


def main():
    phone_book = PhoneBook()

    while True:
        display_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Name: ")
            phone = input("Phone: ")
            email = input("Email: ")
            is_business = input("Business contact? (y/n): ")
            if is_business.lower() == "y":
                business_name = input("Business name: ")
                contact = BusinessContact(name, phone, email, business_name)
            else:
                contact = Contact(name, phone, email)
                phone_book += contact
            print("Contact added successfully!")

        elif choice == "2":
            name = input("Name of contact to remove: ")
            if phone_book.remove_contact(name):
                print("Contact removed successfully!")
            else:
                print("Contact not found.")

        elif choice == "3":
            name = input("Name of contact to update: ")
            if phone_book.search_contact(name):
                new_name = input("New name: ")
                new_phone = input("New phone: ")
                new_email = input("New email: ")
                phone_book.update_contact(name, new_name, new_phone, new_email)
                print("Contact updated successfully!")
            else:
                print("Contact not found.")

        elif choice == "4":
            name = input("Name to search: ")
            contact = phone_book.search_contact(name)
            if contact:
                print(contact)
            else:
                print("Contact not found.")

        elif choice == "5":
            phone_book.display_contacts()

        elif choice == "6":
            print(f"Total contacts: {len(phone_book)}")

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, try again.")


main()