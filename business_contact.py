from contact import Contact


class BusinessContact(Contact):
    def __init__(self, name, phone, email, business_name):
        super().__init__(name, phone, email)
        self.business_name = business_name

    def __str__(self):
        return f"{super().__str__()}, Business: {self.business_name}"


