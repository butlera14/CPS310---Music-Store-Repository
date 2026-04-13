class StoreManager:
        def __init__(self, employeeID, status):
                self.employeeID = employeeID
                self.status = status

        def displayInfo(self):
                print("EmployeeID: " + self.employeeID + "\nStatus: " + self.status)

