
class StudyRoomRepository:
    def __init__(self):
        self.students = {}
        self.rooms = {}
        self.reservations = []
        self.room_availability = []

    def addStudent(self, student):
        self.students[student.studentId] = student

    def getStudent(self, studentId):
        return self.students.get(studentId)

    def addRoom(self, room):
        self.rooms[room.roomNumber] = room

    def getRoom(self, roomNumber):
        return self.rooms.get(roomNumber)

    def getAllRooms(self):
        return list(self.rooms.values())

    def addReservation(self, reservation):
        self.reservations.append(reservation)

    def getAllReservations(self):
        return self.reservations

    def addRoomAvailability(self, availability):
        self.room_availability.append(availability)

    def getRoomAvailability(self):
        return self.room_availability
