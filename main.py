from datetime import datetime

from student_portal.student import Student
from student_portal.student_portal import StudentPortal
from library_staff_portal.library_staff import LibraryStaff
from library_staff_portal.library_staff_portal import LibraryStaffPortal
from room_catalog.study_room import StudyRoom
from room_catalog.room_catalog import RoomCatalog
from study_room_repository.study_room_repository import StudyRoomRepository
from booking_policy_service.booking_policy import BookingPolicy
from booking_policy_service.booking_policy_service import BookingPolicyService
from reservation_service.reservation_service import ReservationService
from availability_management.availability_management import AvailabilityManagement


ROOM_DATA = [
    ("105", 12), ("106", 10), ("107", 15), ("204B", 4),
    ("206", 8), ("207", 6), ("208", 8),
    ("304 - Family Study Room", 6),
]


def read_datetime(prompt):
    value = input(prompt).strip()
    return datetime.strptime(value, "%Y-%m-%d %I:%M %p")


def show_rooms(rooms):
    print("\\n========== SUU STUDY ROOMS ==========")
    for index, room in enumerate(rooms, 1):
        print(f"{index}. Room {room.roomNumber} - Maximum {room.capacity} people")
    print("=====================================")


def show_reservations(reservations):
    if not reservations:
        print("\\nYou have no upcoming reservations.")
        return
    print("\\n========== UPCOMING RESERVATIONS ==========")
    for r in reservations:
        print(
            f"{r.reservationId} | Room {r.room.roomNumber} | "
            f"{r.startTime.strftime('%b %d, %Y %I:%M %p')} - "
            f"{r.endTime.strftime('%I:%M %p')} | {r.status}"
        )
    print("===========================================")


def student_menu(portal):
    while True:
        print("\\n========== STUDENT PORTAL ==========")
        print("1. Search rooms and make a reservation")
        print("2. View upcoming reservations")
        print("3. Cancel a reservation")
        print("4. Sign out")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                start = read_datetime("Start (YYYY-MM-DD HH:MM AM/PM): ")
                end = read_datetime("End   (YYYY-MM-DD HH:MM AM/PM): ")
            except ValueError:
                print("Invalid date/time. Example: 2026-12-01 02:00 PM")
                continue

            if end <= start:
                print("End time must be after start time.")
                continue

            rooms = portal.searchAvailableRooms(start, end)
            if not rooms:
                print("No rooms are available for that time.")
                continue

            show_rooms(rooms)
            try:
                number = int(input("Choose a room number: "))
                if number < 1 or number > len(rooms):
                    print("Invalid room selection.")
                    continue
            except ValueError:
                print("Enter a valid number.")
                continue

            portal.selectRoom(rooms[number - 1])
            portal.selectTime(start, end)
            reservation, message = portal.confirmReservation()
            print("\\n" + message)
            if reservation:
                print("\\n========== RESERVATION DETAILS ==========")
                print("Reservation ID:", reservation.reservationId)
                print("Student:", portal.student.name)
                print("Room:", reservation.room.roomNumber)
                print("Start:", reservation.startTime.strftime("%B %d, %Y at %I:%M %p"))
                print("End:", reservation.endTime.strftime("%B %d, %Y at %I:%M %p"))
                print("Status:", reservation.status)
                print("=========================================")

        elif choice == "2":
            show_reservations(portal.viewUpcomingReservations())

        elif choice == "3":
            upcoming = portal.viewUpcomingReservations()
            show_reservations(upcoming)
            if upcoming:
                reservation_id = input("Enter reservation ID to cancel: ").strip()
                target = next(
                    (r for r in upcoming if r.reservationId == reservation_id),
                    None
                )
                if target is None:
                    print("Reservation ID not found.")
                else:
                    success, message = portal.cancelReservation(target)
                    print(message)

        elif choice == "4":
            print("Student signed out.")
            return
        else:
            print("Please choose 1, 2, 3, or 4.")


def staff_menu(portal):
    while True:
        print("\\n========== LIBRARY STAFF PORTAL ==========")
        print("1. View rooms")
        print("2. Mark a room unavailable")
        print("3. Restore room availability")
        print("4. Sign out")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_rooms(portal.viewRooms())
            for room in portal.viewRooms():
                for period in room.roomAvailability.getUnavailablePeriods():
                    print(
                        f"Room {room.roomNumber}: unavailable "
                        f"{period['startTime'].strftime('%b %d %I:%M %p')} - "
                        f"{period['endTime'].strftime('%b %d %I:%M %p')} "
                        f"({period['reason']})"
                    )

        elif choice in ("2", "3"):
            rooms = portal.viewRooms()
            show_rooms(rooms)
            try:
                number = int(input("Choose a room number: "))
                if number < 1 or number > len(rooms):
                    print("Invalid room selection.")
                    continue
            except ValueError:
                print("Enter a valid number.")
                continue

            room = rooms[number - 1]
            if choice == "2":
                try:
                    start = read_datetime("Unavailable start (YYYY-MM-DD HH:MM AM/PM): ")
                    end = read_datetime("Unavailable end   (YYYY-MM-DD HH:MM AM/PM): ")
                except ValueError:
                    print("Invalid date/time format.")
                    continue
                reason = input("Reason: ").strip()
                success, message = portal.updateAvailability(
                    room, start, end, reason
                )
                print(message)
            else:
                # For this prototype, restore all staff blocks for the selected room.
                success, message = portal.updateAvailability(
                    room, None, None, None
                )
                print(message)

        elif choice == "4":
            print("Library staff signed out.")
            return
        else:
            print("Please choose 1, 2, 3, or 4.")


def main():
    print("====================================")
    print("     SUU STUDY ROOM BOOKING SYSTEM")
    print("====================================")
    print("Booking rules:")
    print("- Maximum reservation: 2 consecutive hours")
    print("- At least 2 hours' advance notice")
    print("- No more than 14 days ahead")
    print("- Reservations from 8:00 AM to 10:00 PM")
    print("- Reservations start and end on the hour")

    repository = StudyRoomRepository()
    for room_number, capacity in ROOM_DATA:
        repository.addRoom(StudyRoom(room_number, capacity))

    room_catalog = RoomCatalog(repository)
    policy = BookingPolicy()
    policy_service = BookingPolicyService(policy)
    reservation_service = ReservationService(repository, policy_service)
    availability_management = AvailabilityManagement(repository)

    # Demonstration identities for this classroom prototype.
    student = Student("S001", "SUU Student", "student@suu.edu")
    student_portal = StudentPortal(student, room_catalog, reservation_service)

    staff = LibraryStaff("ST001", "Library Staff")
    staff_portal = LibraryStaffPortal(staff, availability_management, repository)

    while True:
        print("\\n========== MAIN MENU ==========")
        print("1. Student sign in")
        print("2. Library staff sign in")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            student_portal.signIn()
            print("Student signed in successfully.")
            student_menu(student_portal)
        elif choice == "2":
            staff_id = input("Staff ID: ").strip()
            if staff_portal.signIn(staff_id):
                print("Library staff signed in successfully.")
                staff_menu(staff_portal)
            else:
                print("Staff sign-in failed. Check the staff ID.")
        elif choice == "3":
            print("Thank you for using the SUU Study Room Booking System.")
            break
        else:
            print("Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
