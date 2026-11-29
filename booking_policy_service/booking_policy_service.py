class BookingPolicyService:
    def __init__(self, bookingPolicy):
        self.bookingPolicy = bookingPolicy

    def validateDuration(self, startTime, endTime):
        return self.bookingPolicy.validateDuration(startTime, endTime)

    def validateAdvanceNotice(self, startTime, currentTime):
        return self.bookingPolicy.validateAdvanceNotice(startTime, currentTime)

    def validateAdvanceLimit(self, startTime, currentTime):
        return self.bookingPolicy.validateAdvanceLimit(startTime, currentTime)
