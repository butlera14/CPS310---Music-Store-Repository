class Template:

    def __init__(self, studentID, cusotmerID, instructorID, startDate, endDate, startTime, duration, instrument, discount, status):
        self.studentID = studentID
        self.customerID = cusotmerID
        self.instructorID = instructorID
        self.startDate = startDate
        self.endDate = endDate
        self.instrument = instrument
        self.startTime = startTime
        self.duration = duration
        self.discount = discount
        self.status = status

    def displayInfo(self):
        print("StudentID: " + self.studentID + "\nCustomerID: " + self.customerID + "\nInsturctorID: " + self.instructorID + "\nStart Date: " + "\nEnd Date: " + self.endDate + "\nInstrument: " + self.instrument + "\nStart Time: " + self.startTime + "\nDuration: " + self.duration + "\nDiscount: " + self.discount + "\nStatus: " + self.status)