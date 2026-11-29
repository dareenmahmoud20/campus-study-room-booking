class LibraryStaffPortal:
    def __init__(self, staff, availabilityManagement, repository):
        self.staff = staff
        self.availabilityManagement = availabilityManagement
        self.repository = repository

    def signIn(self, staffId):
        return staffId == self.staff.staffId

    def viewRooms(self):
        return self.repository.getAllRooms()

    def updateAvailability(self, room, startTime, endTime, reason=None):
        if reason is not None:
            return self.availabilityManagement.markRoomUnavailable(
                room, startTime, endTime, reason
            )
        return self.availabilityManagement.markRoomAvailable(room)