class GiftCard:

    def __init__(self, cardID, cardNumber, cardPin, balance, expirationDate, status):
        self.cardID = cardID
        self.cardNumber = cardNumber
        self.cardPin = cardPin
        self.balance = balance
        self.expirationDate = expirationDate
        self.status = status

    def displayInfo(self):
        print("CardID: " + self.cardID + "\nCard Number: " + self.cardNumber + "\nCard Pin: " + self.cardPin + "\nBalacne: " + self.balance + "\nExpiration Date: " + self.expirationDate + "\nStatus: " + self.status)