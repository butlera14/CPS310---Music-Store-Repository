class StoreManager:
        def __init__(self, employeeID, status):
                self.employeeID = employeeID
                self.status = status

        def displayInfo(self):
                print("EmployeeID: " + self.employeeID + "\nStatus: " + self.status)

def addEmployee():
        # must comapre to make sure the ID doesn't already exist in the database before adding the new employee
        employeeID: str = input("Please input the new Employee's ID:")
        firstName: str = input("Please input the Employee's first name:")
        middleInitial: str = input("Please input the Employee's middle initial:")
        lastName: str = input("Please input the Employee's last name:")
        
        # Get Employee phone number and validate it
        while True:
            print("Please input the Employee's phone number (10 digits):")
            phoneInput: str = input()
            if len(phoneInput) == 10 and phoneInput.isdigit():
                phone = int(phoneInput)
                break
            else:
                print("Invalid phone number (" + phoneInput + "). Please enter a 10-digit number.")

        # Get Employee email and validate it
        while True:
                email: str = input("Please input the Employee's email:")
                if "@" in email and "." in email:
                    break
                else:
                    print("Invalid email address (" + email + "). Please enter a valid email.")

        # Get DoB and validate it
        while True:
            dateOfBirth: str = input("Please input the Employee's date of birth (MM.DD.YYYY):")
            if len(dateOfBirth) == 10 and dateOfBirth[2] == '.' and dateOfBirth[5] == '.':
                break
            else:
                print("Invalid date format. Please enter a date in MM.DD.YYYY format.")

        # Get hourly rate and validate it
        # need to check and see if hourly rate is a valid number (postive & only 2 decimal places at most)
        while True:
                hourlyRate: float = float(input("Please input the Employee's hourly rate:"))
                if (hourlyRate >= 0 &&   ):
                        break
                else:
                        print("Invalid hourly rate (" + str(hourlyRate) + "). Please enter a valid rate.")

        # Get Employee status and validate it
        status: str = input("Please input the Employee's status (Store Manager, Restocker, Technition, Instructor, Cashier):")
        while True:
                if status in ["Store Manager", "Restocker", "Technition", "Instructor", "Cashier"]:
                        break
                else:
                        print("Invalid status (" + status + "). Please enter a valid status (Store Manager, Restocker, Technition, Instructor, Cashier).")

def removeEmployee():
        #need to make it so it compares IDS in db with input and if it finds a match, it removes that employee from the db
        employeeID: str = input("Please input the Employee's ID:")

def updateEmployeeRole():
        #need to make it so it compares IDS in db with input and if it finds a match, it updates that employee's role in the db
        employeeID: str = input("Please input the Employee's ID:")
        newRole: str = input("Please input the Employee's new role (Store Manager, Restocker, Technition, Instructor, Cashier):")
        while True:
                if newRole in ["Store Manager", "Restocker", "Technition", "Instructor", "Cashier"]:
                        break
                else:
                        print("Invalid role (" + newRole + "). Please enter a valid role (Store Manager, Restocker, Technition, Instructor, Cashier).") 


def updateEmployee():       
        #need to make it so it compares IDS in db with input and if it finds a match, it updates that employee's info in the db
        employeeID: str = input("Please input the Employee's ID:")       
        firstName: str = input("Please input the Employee's first name:")
        middleInitial: str = input("Please input the Employee's middle initial:")
        lastName: str = input("Please input the Employee's last name:")
        
        # Get Employee phone number and validate it
        while True:
            print("Please input the Employee's phone number (10 digits):")
            phoneInput: str = input()
            if len(phoneInput) == 10 and phoneInput.isdigit():
                phone = int(phoneInput)
                break
            else:
                print("Invalid phone number (" + phoneInput + "). Please enter a 10-digit number.")

        # Get Employee email and validate it
        while True:
                email: str = input("Please input the Employee's email:")
                if "@" in email and "." in email:
                    break
                else:
                    print("Invalid email address (" + email + "). Please enter a valid email.")

        # Get DoB and validate it
        while True:
            dateOfBirth: str = input("Please input the Employee's date of birth (MM.DD.YYYY):")
            if len(dateOfBirth) == 10 and dateOfBirth[2] == '.' and dateOfBirth[5] == '.':
                break
            else:
                print("Invalid date format. Please enter a date in MM.DD.YYYY format.")


def ChangeEmployeePay():
        #need to make it so it compares IDS in db with input and if it finds a match, it updates that employee's pay in the db
        employeeID: str = input("Please input the Employee's ID:")
        # Get hourly rate and validate it
        # need to check and see if hourly rate is a valid number (postive & only 2 decimal places at most)
        while True:
                hourlyRate: float = float(input("Please input the Employee's new hourly rate:"))
                if (hourlyRate >= 0 &&   ):
                        break
                else:
                        print("Invalid hourly rate (" + str(hourlyRate) + "). Please enter a valid rate.")

def changeEmployeeID():
        #need to make it so it compares IDS in db with input and if it finds a match, it updates that employee's ID in the db
        employeeID: str = input("Please input the Employee's current ID:")
        newEmployeeID: str = input("Please input the Employee's new ID:")