class RoomAvailability:
    def __init__(self):
        self.unavailablePeriods = []

    def isUnavailable(self, startTime, endTime) -> bool:
        for period in self.unavailablePeriods:
            if startTime < period["endTime"] and endTime > period["startTime"]:
                return True
        return False

    def setUnavailable(self, startTime, endTime, reason: str):
        if endTime <= startTime:
            raise ValueError("Unavailable period end must be after its start.")
        self.unavailablePeriods.append({
            "startTime": startTime,
            "endTime": endTime,
            "reason": reason.strip()
        })

    def clearUnavailable(self, startTime=None, endTime=None):
        if startTime is None and endTime is None:
            self.unavailablePeriods.clear()
            return
        self.unavailablePeriods = [
            p for p in self.unavailablePeriods
            if not (p["startTime"] == startTime and p["endTime"] == endTime)
        ]

    def getUnavailablePeriods(self):
        return list(self.unavailablePeriods)
