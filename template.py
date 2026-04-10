class Template:

    def __init__(self, ID, status):
        self.ID = ID
        self.status = status

    def displayInfo(self):
        print("ID: " + self.ID + "\nStatus: " + self.status)