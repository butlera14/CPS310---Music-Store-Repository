class Cashier:

    def __init__(self, employeeID, registerPassword, status):
        self.employeeID = employeeID
        self.registerPassword = registerPassword
        self.status = status

    def displayInfo(self):
        print("EmployeeID: " + self.employeeID + "\nRegister Password: " + self.registerPassword + "\nStatus: " + self.status)