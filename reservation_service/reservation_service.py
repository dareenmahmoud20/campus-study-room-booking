from datetime import datetime
from reservation_service.reservation import Reservation


class ReservationService:
    def __init__(self, repository, bookingPolicyService):
        self.repository = repository
        self.bookingPolicyService = bookingPolicyService
        self.nextReservationId = 1

    def confirmReservation(
        self, student, room, startTime, endTime, currentTime=None
    ):
        if currentTime is None:
            currentTime = datetime.now()

        if not self.bookingPolicyService.validateDuration(startTime, endTime):
            return None, "Reservation cannot exceed 2 hours and must have a positive duration."
        if not self.bookingPolicyService.validateAdvanceNotice(startTime, currentTime):
            return None, "Reservations must be made at least 2 hours in advance."
        if not self.bookingPolicyService.validateAdvanceLimit(startTime, currentTime):
            return None, "Reservations cannot be made more than 14 days ahead."

        # SUU library time-window rule: hourly starts, 8 AM through 10 PM.
        if startTime.minute != 0 or endTime.minute != 0:
            return None, "Reservations must start and end on the hour."
        if startTime.hour < 8 or endTime.hour > 22:
            return None, "Reservations are only available between 8:00 AM and 10:00 PM."

        # Recheck availability at confirmation, including staff blocks and bookings.
        if not room.isAvailable(startTime, endTime):
            return None, "This room is no longer available. Please select another room or time."

        reservation = Reservation(
            f"R{self.nextReservationId:03d}", student=student, room=room
        )
        if not reservation.create(startTime, endTime):
            return None, "Unable to create reservation."
        if not reservation.confirmReservation():
            return None, "Unable to confirm reservation."

        # Keep repository and room availability synchronized.
        self.repository.addReservation(reservation)
        room.reservations.append(reservation)
        student.reservations.append(reservation)
        self.nextReservationId += 1
        return reservation, "Reservation confirmed successfully!"

    def cancelReservation(self, student, reservation):
        if reservation not in student.reservations:
            return False, "That reservation does not belong to this student."
        if not reservation.cancel():
            return False, "Only confirmed reservations can be cancelled."
        return True, "Reservation cancelled successfully."
