from availability_management.room_availability import RoomAvailability


class StudyRoom:
    def __init__(self, roomNumber: str, capacity: int):
        self.roomNumber = roomNumber
        self.capacity = capacity
        self.roomAvailability = RoomAvailability()
        self.reservations = []

    def isAvailable(self, startTime, endTime) -> bool:
        if self.roomAvailability.isUnavailable(startTime, endTime):
            return False

        for reservation in self.reservations:
            if reservation.status == "Confirmed":
                if startTime < reservation.endTime and endTime > reservation.startTime:
                    return False
        return True
