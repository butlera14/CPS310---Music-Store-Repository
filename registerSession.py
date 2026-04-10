class RegisterSession:

    def __init__(self, sessionID, cashierID, date, startTime, endTime, startBalance, endBalance, status):
        self.sessionID = sessionID
        self.cashierID = cashierID
        self.date = date
        self.startTime = startTime
        self.endTime = endTime
        self.startBalance = startBalance
        self.endBalance = endBalance
        self.status = status

    def displayInfo(self):
        print("sessionID: " + self.sessionID + "\nCashierID: " + self.cashierID + "\nDate: " + self.date + "\nStart Time: " + self.startTime + "\nEnd Time: " + self.endTime + "\nStart Balance: " + self.startBalance + "\nEnd Balance: " + self.endBalance + "\nStatus: " + self.status)