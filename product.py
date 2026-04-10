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
        print("ProductID: " + self.productID + "\nSupplierID: " + self.supplierID + "\nName: " + self.name + "\nPrice: " + self.price +
              "\nDescription: " + self.description + "\nQuantity: " + self.quantity + "\nStatus: " + self.status)

