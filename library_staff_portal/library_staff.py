class LibraryStaff:
    def __init__(self, staffId: str, name: str):
        self.staffId = staffId
        self.name = name

    def markRoomUnavailable(self, room, startTime, endTime, reason: str):
        room.roomAvailability.setUnavailable(startTime, endTime, reason)

    def markRoomAvailable(self, room):
        room.roomAvailability.clearUnavailable(startTime=None, endTime=None)
