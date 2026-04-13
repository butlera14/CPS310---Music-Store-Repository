class GiftCard:

    def __init__(self, cardNumber, cardPin, balance=0, status="Inactive"):
        self.cardNumber = cardNumber
        self.cardPin = cardPin
        self.balance = balance
        self.status = status

    def activate(self, amount, paymentType, paymentAmount=None):
        total = amount

        print(f"Gift Card Amount: {total:.2f}")

        if self.status == "Active":
            return "Card is already activated"
        
        if paymentType == "Cash":                                               #Add Balance if Cash
            if paymentAmount is None:
                return "Must have payment"
            
            if paymentAmount < total:
                return "Not enough cash"
            
            
            self.balance = amount
            self.status = "Active"
            change = paymentAmount - total

            return {"Type": "Cash", "Change": change, "Balance": self.balance}
        
        elif paymentType == "Card":                                             #Add Balance if Card
            self.balance = amount
            self.status = "Active"
            return {"Type": "Card", "Balance": self.balance}

        else:
            return "Invalid Payment"

    def displayInfo(self):
        print("\nCard Number: " + self.cardNumber + "\nCard Pin: " + str(self.cardPin) + "\nBalance: " + str(self.balance) + "\nStatus: " + self.status)