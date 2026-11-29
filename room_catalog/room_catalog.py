class RoomCatalog:
    def __init__(self, repository):
        self.repository = repository

    def getAvailableRooms(self, startTime, endTime):
        if endTime <= startTime:
            return []
        return [
            room for room in self.repository.getAllRooms()
            if room.isAvailable(startTime, endTime)
        ]
