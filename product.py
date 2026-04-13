class Product: 

    def __init__(self, productID, supplierID, name, price, description, quantity, status):
        self.productID = productID
        self.supplierID = supplierID
        self.name = name
        self.price = price
        self.quantity = quantity
        self.description = description
        self.status = status

    def displayInfo(self):
        print("ProductID: " + str(self.productID) + "\nSupplierID: " + str(self.supplierID) + "\nName: " + self.name + "\nPrice: " + str(self.price) +
              "\nDescription: " + self.description + "\nQuantity: " + str(self.quantity) + "\nStatus: " + self.status)

