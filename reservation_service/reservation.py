class Reservation:
    def __init__(self, reservationId: str, student=None, room=None):
        self.reservationId = reservationId
        self.student = student
        self.room = room
        self.startTime = None
        self.endTime = None
        self.status = "Pending"

    def confirmReservation(self) -> bool:
        if self.startTime is None or self.endTime is None:
            return False
        self.status = "Confirmed"
        return True

    def create(self, startTime, endTime) -> bool:
        if endTime <= startTime:
            return False
        self.startTime = startTime
        self.endTime = endTime
        self.status = "Pending"
        return True

    def cancel(self) -> bool:
        if self.status != "Confirmed":
            return False
        self.status = "Cancelled"
        return True

    def getDuration(self) -> int:
        if self.startTime is None or self.endTime is None:
            return 0
        return int((self.endTime - self.startTime).total_seconds() / 3600)
