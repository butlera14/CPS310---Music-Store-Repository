class PracticeRoom:

    def __init__(self, roomID, roomNumber, status):
        self.roomID = roomID
        self.roomNumber = roomNumber
        self.status = status

    def displayInfo(self):
        print("RoomID: " + self.roomID + "\nRoom Number: " + self.roomNumber + "\nStatus: " + self.status)