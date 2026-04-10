class Employee:

    def __init__(self, employeeID, first, middleInitial, last, phone, email, dateOfBirth, hourlyRate, status):
        self.employeeID = employeeID
        self.first = first
        self. middleInitial = middleInitial
        self.last = last
        self.phone = phone
        self.email = email
        self.dateOfBirth = dateOfBirth
        self.hourlyRate = hourlyRate
        self.status = status

    def displayInfo(self):
        print("EmployeeID: " + self.employeeID + "\nFirst: " + self.first + "\nMiddle Initial: " + self.middleInitial + "\nLast: " + self.last + "\nPhone: " + self.phone + "\nEmail: " + self.email + "\nDate of Birth: " + self.dateOfBirth + "\nHourly Rate: " + self.hourlyRate + "\nStatus: " + self.status)