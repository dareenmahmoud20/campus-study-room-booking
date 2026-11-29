from datetime import timedelta


class BookingPolicy:
    def __init__(self):
        self.maxDurationHours = 2
        self.minimumAdvanceHours = 2
        self.maximumAdvanceDays = 14

    def validateDuration(self, startTime, endTime) -> bool:
        duration = endTime - startTime
        return timedelta(0) < duration <= timedelta(hours=self.maxDurationHours)

    def validateAdvanceNotice(self, startTime, currentTime) -> bool:
        return startTime >= currentTime + timedelta(hours=self.minimumAdvanceHours)

    def validateAdvanceLimit(self, startTime, currentTime) -> bool:
        latest_start = currentTime + timedelta(days=self.maximumAdvanceDays)
        return currentTime < startTime <= latest_start
