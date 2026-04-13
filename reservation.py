class Reservation:

    def __init__(self, reservationID, instructorID, roomID, date, startTime, duration, status):
        self.reservationID = reservationID
        self.instructorID = instructorID
        self.roomID = roomID
        self.date = date
        self.startTime = startTime
        self.duration = duration
        self.status = status

    def displayInfo(self):
        print("ReservationID: " + self.reservationID + "\nInstructorID: " + self.instructorID + "\nRoomID: " + self.roomID + "\nDate: " + self.date + "\nStart Time: " + self.startTime + "\nDuration: " + self.duration + "\nStatus: " + self.status)