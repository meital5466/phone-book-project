from searchable import Searchable


class PhoneBook(Searchable):
    def __init__(self):
        self.__contacts = []

    def add_contact(self, contact):
        self.__contacts.append(contact)

    def display_contacts(self):
        if len(self.__contacts) == 0:
            print("The phone book is empty.")
        for contact in self.__contacts:
            print(contact)

    def search_contact(self, name):
        for contact in self.__contacts:
            if contact.name.lower() == name.lower():
                return contact
        return None

    def remove_contact(self, name):
        contact = self.search_contact(name)
        if contact:
            self.__contacts.remove(contact)
            return True
        return False

    def update_contact(self, name, new_name, new_phone, new_email):
        contact = self.search_contact(name)
        if contact:
            contact.name = new_name
            contact.phone = new_phone
            contact.email = new_email
            return True
        return False

    def __len__(self):
        return len(self.__contacts)
    def __add__(self, contact):
        self.add_contact(contact)
        return self

