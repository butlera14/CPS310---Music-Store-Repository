class Transaction:

    def __init__(self, transactionID, cashierID, status):
        self.transactionID = transactionID
        self.cashierID = cashierID
        self.status = status

    def displayInfo(self):
        print("TransactionID: " + self.transactionID + "\nCashierID: " + self.cashierID + "\nStatus: " + self.status)