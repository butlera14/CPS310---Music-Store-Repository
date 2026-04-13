class Transaction:

    TAX = 1.075     #Tax amount in Dayton

    def __init__(self, transactionID, cashierID, status):
        self.transactionID = transactionID
        self.cashierID = cashierID
        self.status = status
        self.items = []

    def addItem(self, item):
        self.items.append(item)                                 #Add Item to List

    def subtotal(self):                                         #Calculate subtotal
        totalAmount = 0
        for i in self.items:
            totalAmount += i.total()
        return totalAmount
    
    def total(self):
        return self.subtotal() * self.TAX                       #Calculate Total with Tax

    def checkout(self, paymentType, paymentAmount=None):        #Checkout
        total = self.total()

        print(f"Total: {total:.2f}")

        if paymentType == "Cash":                               #If Cash, calculate Change
            if paymentAmount is None:
                return "Must have payment"                       
            if paymentAmount < total:
                return "Not enough cash"
            
            change = paymentAmount - total
            self.status = "Complete"
            return change
        
        elif paymentType == "Card": 
            self.status = "Complete"
            return "Approved"
        
        else:
            return "Invalid Payment"
        



    def displayInfo(self):
        print(f"TransactionID: {self.transactionID}\n"
              f"CashierID: {self.cashierID}\n"
              f"Status: {self.status}\n"
              f"Subtotal: {self.subtotal()}\n"
              f"Total: {self.total()}\n")