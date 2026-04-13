class TransactionItem:

    def __init__(self, transactionItemID, transactionID, product, quantity, status):
        self.transactionItemID = transactionItemID
        self.transactionID = transactionID
        self.product = product
        self.quantity = quantity
        self.status = status

    def total(self):
        return self.product.price * self.quantity

    def displayInfo(self):
        print("TransactionItemID: " + self.transactionItemID + "\nTransactionID: " + self.transactionID + "\nProductID: " + self.productID + "\nQuantity: " + str(self.quantity) + "\nStatus: " + self.status)