class Technician:

    def __init__(self, employeeID, specialty, status):
        self.employeeID = employeeID
        self.specialty = specialty
        self.status = status

    def displayInfo(self):
        print("EmployeeID: " + self.employeeID + "\nSpecialty: " + self.specialty + "\nStatus: " + self.status)