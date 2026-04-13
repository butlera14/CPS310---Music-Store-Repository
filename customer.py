class Template:

    def __init__(self, customerID, first, middleInitial, last, phone, email, newsLetter, status):
        self.customerID = customerID
        self.first = first
        self.middleInitial = middleInitial
        self.last = last
        self.phone = phone
        self.email = email
        if newsLetter == 1:
            self.newsLetter = True
        else:
            self.newsLetter = False
        self.status = status

    def displayInfo(self):
        print("CustomerID: " + self.customerID + "\nFirst: " + self.first + "\nMiddle Initial: " + self.middleInitial + "\nLast: " + self.last + "\nPhone: " + self.phone + "\nEmail: " + self.email + "\nNewsletter: " + self.newsLetter + "\nStatus: " + self.status)