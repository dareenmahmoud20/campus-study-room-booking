class StudentPortal:
    def __init__(self, student, roomCatalog, reservationService):
        self.student = student
        self.roomCatalog = roomCatalog
        self.reservationService = reservationService
        self.selectedRoom = None
        self.startTime = None
        self.endTime = None

    def signIn(self):
        return True

    def searchAvailableRooms(self, startTime, endTime):
        return self.roomCatalog.getAvailableRooms(startTime, endTime)

    def selectRoom(self, room):
        self.selectedRoom = room

    def selectTime(self, startTime, endTime):
        self.startTime = startTime
        self.endTime = endTime

    def confirmReservation(self, currentTime=None):
        if self.selectedRoom is None:
            return None, "Please select a room first."
        if self.startTime is None or self.endTime is None:
            return None, "Please select a reservation time."

        reservation, message = self.reservationService.confirmReservation(
            self.student, self.selectedRoom, self.startTime,
            self.endTime, currentTime
        )
        return reservation, message

    def viewUpcomingReservations(self):
        return self.student.viewUpcomingReservations()

    def cancelReservation(self, reservation):
        return self.reservationService.cancelReservation(
            self.student, reservation
        )
