class Supplier:

    def __init__(self, supplierID, name, email, phone, description, status):
        self.supplierID = supplierID
        self.name = name
        self.email = email
        self.phone = phone
        self.description = description
        self.status = status

    def displayInfo(self):
        print("SupplierID: " + self.supplierID + "\nName: " + self.name + "\nEmail: " + self.email + "\nPhone: " + self.phone + "\nDescription: " + self.description + "\nStatus: " + self.status)