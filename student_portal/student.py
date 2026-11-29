class Student:
    def __init__(self, studentId: str, name: str, email: str):
        self.studentId = studentId
        self.name = name
        self.email = email
        self.reservations = []

    def viewUpcomingReservations(self):
        return [
            reservation for reservation in self.reservations
            if reservation.status == "Confirmed"
        ]

    def cancelReservation(self, reservation) -> bool:
        if reservation not in self.reservations:
            return False
        return reservation.cancel()
