class Template:

    def __init__(self, repairID, technicianID, customerID, instrumentName, serialNumber, brand, problemDescription, repairSummary, laborHours, status):
        self.repairID = repairID
        self.technicianID = technicianID
        self.customerID = customerID
        self.instrumentName = instrumentName
        self.serialNumber = serialNumber
        self.brand = brand
        self.problemDescription = problemDescription
        self.repairSummary = repairSummary
        self.laborHours = laborHours
        self.status = status

    def displayInfo(self):
        print("RepairID: " + self.repairID + "\nTechnicianId: " + self.technicianID + "\nCustomerID: " + self.customerID + "\nInstrument Name: " + self.instrumentName + "\nSerical Number: " + self.serialNumber + "\nBrand: " + self.brand + "\nProblem Description: " + self.problemDescription + "\nRepair Summary: " + self.repairSummary + "\nLabor Hours: " + self.laborHours + "\nStatus: " + self.status)