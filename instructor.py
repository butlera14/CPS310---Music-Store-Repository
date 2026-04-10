class Instructor:

    def __init__(self, employeeID, bio, lessonRate, status):
        self.employeeID = employeeID
        self.bio = bio
        self.lessonRate = lessonRate
        self.status = status

    def displayInfo(self):
        print("EmployeeID: " + self.employeeID + "\nBio: " + self.bio + "\nLesson Rate: " + self.lessonRate + "\nStatus: " + self.status)