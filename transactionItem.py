class TransactionItem:

    def __init__(self, transactionItemID, transactionID, productID, quantity, status):
        self.transactionItemID = transactionItemID
        self.transactionID = transactionID
        self.productID = productID
        self.quantity = quantity
        self.status = status

    def displayInfo(self):
        print("TransactionItemID: " + self.transactionItemID + "\nTransactionID: " + self.transactionID + "\nProductID: " + self.productID + "\nQuantity: " + self.quantity + "\nStatus: " + self.status)