class AvailabilityManagement:
    def __init__(self, repository):
        self.repository = repository

    def markRoomUnavailable(self, room, startTime, endTime, reason):
        if room not in self.repository.getAllRooms():
            return False, "Room was not found."
        if not reason or not reason.strip():
            return False, "Please provide a reason."
        try:
            room.roomAvailability.setUnavailable(
                startTime, endTime, reason.strip()
            )
        except ValueError as error:
            return False, str(error)
        return True, "Room marked unavailable successfully."

    def markRoomAvailable(self, room, startTime=None, endTime=None):
        if room not in self.repository.getAllRooms():
            return False, "Room was not found."
        room.roomAvailability.clearUnavailable(startTime, endTime)
        return True, "Room availability updated successfully."
