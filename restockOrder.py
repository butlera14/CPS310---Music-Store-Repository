class RestockOrder:

    def __init__(self, restockID, productID, quantity, details, status):
        self.restockID = restockID
        self.productID = productID
        self.quantity = quantity
        self.details = details
        self.status = status

    def displayInfo(self):
        print("RestockID: " + self.restockID + "\nProductID: " + self.productID + "\nQuantity: " + self.quantity + "\nDetails: " + self.details + "\nStatus: " + self.status)