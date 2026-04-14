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

    def updateProductStock():
        #need to make it so it compares product IDs in db with input and if it finds a match, it updates that product's stock in the db
        productID: str = input("Please input the Product's ID:")
        newStock: int = int(input("Please input the Product's new stock quantity:"))

    def listProduct():
        #need to make it so it compares product IDs in db with input and if it finds a match, it lists that product in the db
        productID: str = input("Please input the Product's ID:")

    def delistProduct():
        #need to make it so it compares product IDs in db with input and if it finds a match, it delists that product in the db
        productID: str = input("Please input the Product's ID:")
    
    def updateProductPrice():
        #need to make it so it compares product IDs in db with input and if it finds a match, it updates that product's price in the db
        productID: str = input("Please input the Product's ID:")
        #need to check to see if pricing is valid
        newPrice: float = float(input("Please input the Product's new price:"))

    def updateProductName():
        #need to make it so it compares product IDs in db with input and if it finds a match, it updates that product's name in the db
        productID: str = input("Please input the Product's ID:")
        newName: str = input("Please input the Product's new name:")

    def updateProductDescription():
        #need to make it so it compares product IDs in db with input and if it finds a match, it updates that product's description in the db
        productID: str = input("Please input the Product's ID:")
        newDescription: str = input("Please input the Product's new description:")

