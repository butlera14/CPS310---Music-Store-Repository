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

    def startRegisterSession(self, startBalance, startTime):            #Start Session with Balance
        self.startBalance = startBalance   
        self.startTime = startTime
        self.status = "Open"

    def endRegisterSession(self, endBalance, endTime):                  #End Session with Final Balnace
        self.endBalance = endBalance
        self.endTime = endTime
        self.status = "Closed"

        expected = self.startBalance #Include self.startBalance + transactions from day (TO-DO)

        difference = self.endBalance - expected

        if difference != 0:
            message = "Discrepancy detected, balance does not match expected"       #Check difference in register
        else:
            message = "No discrepancies"

        return {"Expected": expected, "Actual": self.endBalance, "Note": message}

    def displayInfo(self):
        print("sessionID: " + self.sessionID + "\nCashierID: " + self.cashierID + "\nDate: " + self.date + "\nStart Time: " + self.startTime + "\nEnd Time: " + self.endTime + "\nStart Balance: " + str(self.startBalance) + "\nEnd Balance: " + str(self.endBalance) + "\nStatus: " + self.status)