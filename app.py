from datetime import datetime
from uuid import uuid4
from flask import Flask, render_template, request, redirect, url_for, session, flash

from student_portal.student import Student
from library_staff_portal.library_staff import LibraryStaff
from library_staff_portal.library_staff_portal import LibraryStaffPortal
from room_catalog.study_room import StudyRoom
from room_catalog.room_catalog import RoomCatalog
from study_room_repository.study_room_repository import StudyRoomRepository
from booking_policy_service.booking_policy import BookingPolicy
from booking_policy_service.booking_policy_service import BookingPolicyService
from reservation_service.reservation_service import ReservationService
from availability_management.availability_management import AvailabilityManagement
from student_portal.student_portal import StudentPortal

app = Flask(__name__)
app.secret_key = "suu-study-room-demo-change-this-key"
ROOM_DATA = [("105", 12), ("106", 10), ("107", 15), ("204B", 4), ("206", 8), ("207", 6), ("208", 8), ("304 - Family Study Room", 6)]

# The existing project classes remain responsible for booking rules and room logic.
repository = StudyRoomRepository()
for number, capacity in ROOM_DATA:
    repository.addRoom(StudyRoom(number, capacity))
room_catalog = RoomCatalog(repository)
policy_service = BookingPolicyService(BookingPolicy())
reservation_service = ReservationService(repository, policy_service)
availability_management = AvailabilityManagement(repository)
# Each browser login receives its own Student object and portal.
# This prevents one student from seeing or cancelling another student's reservations.
student_portals = {}
staff = LibraryStaff("ST001", "Library Staff")
staff_portal = LibraryStaffPortal(staff, availability_management, repository)

def parse_dt(value):
    return datetime.strptime(value, "%Y-%m-%dT%H:%M")

def logged_in(role):
    return session.get("role") == role

def current_student_portal():
    student_id = session.get("student_id")
    return student_portals.get(student_id)

@app.route("/")
def home():
    if session.get("role") == "student":
        return redirect(url_for("student_home"))
    if session.get("role") == "staff":
        return redirect(url_for("staff_home"))
    return render_template("index.html")

@app.route("/login/student", methods=["POST"])
def student_login():
    name = request.form.get("name", "").strip() or "SUU Student"
    # Create a new identity for this login instead of reusing one global student.
    student_id = f"S-{uuid4().hex[:10].upper()}"
    student = Student(student_id, name[:60], f"{student_id.lower()}@demo.suu.edu")
    repository.addStudent(student)
    portal = StudentPortal(student, room_catalog, reservation_service)
    portal.signIn()
    student_portals[student_id] = portal
    session.clear()
    session["role"] = "student"
    session["student_id"] = student_id
    return redirect(url_for("student_home"))

@app.route("/login/staff", methods=["POST"])
def staff_login():
    staff_id = request.form.get("staff_id", "").strip()
    if staff_portal.signIn(staff_id):
        session["role"] = "staff"
        return redirect(url_for("staff_home"))
    flash("Staff ID not recognized. For this class demo, use ST001.", "error")
    return redirect(url_for("home"))

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))

@app.route("/student")
def student_home():
    if not logged_in("student"): return redirect(url_for("home"))
    portal = current_student_portal()
    if portal is None:
        session.clear()
        return redirect(url_for("home"))
    reservations = portal.viewUpcomingReservations()
    return render_template("student.html", name=portal.student.name, reservations=reservations, rooms=repository.getAllRooms())

@app.route("/search", methods=["POST"])
def search():
    if not logged_in("student"): return redirect(url_for("home"))
    try:
        start, end = parse_dt(request.form["start"]), parse_dt(request.form["end"])
        if end <= start: raise ValueError
        portal = current_student_portal()
        if portal is None:
            session.clear()
            return redirect(url_for("home"))
        rooms = portal.searchAvailableRooms(start, end)
        session["search_start"], session["search_end"] = start.isoformat(), end.isoformat()
        session["search_rooms"] = [r.roomNumber for r in rooms]
        if not rooms: flash("No rooms are available for that date and time.", "info")
        return render_template("search_results.html", rooms=rooms, start=start, end=end)
    except (ValueError, KeyError):
        flash("Please enter a valid start and end date/time.", "error")
        return redirect(url_for("student_home"))

@app.route("/book/<path:room_number>", methods=["POST"])
def book(room_number):
    if not logged_in("student"): return redirect(url_for("home"))
    portal = current_student_portal()
    if portal is None:
        session.clear()
        return redirect(url_for("home"))
    room = repository.getRoom(room_number)
    try:
        start, end = datetime.fromisoformat(session["search_start"]), datetime.fromisoformat(session["search_end"])
        if room is None or room_number not in session.get("search_rooms", []): raise ValueError
        portal.selectRoom(room)
        portal.selectTime(start, end)
        reservation, message = portal.confirmReservation()
        flash((f"Reservation {reservation.reservationId} confirmed for Room {room.roomNumber}." if reservation else message), "success" if reservation else "error")
    except (ValueError, KeyError):
        flash("Please search for an available room again before booking.", "error")
    return redirect(url_for("student_home"))

@app.route("/cancel/<reservation_id>", methods=["POST"])
def cancel(reservation_id):
    if not logged_in("student"): return redirect(url_for("home"))
    portal = current_student_portal()
    if portal is None:
        session.clear()
        return redirect(url_for("home"))
    # Search only this logged-in student's reservations. The service also checks ownership.
    target = next((r for r in portal.viewUpcomingReservations() if r.reservationId == reservation_id), None)
    if target is None: flash("Reservation not found.", "error")
    else:
        ok, message = portal.cancelReservation(target)
        flash(message, "success" if ok else "error")
    return redirect(url_for("student_home"))

@app.route("/staff")
def staff_home():
    if not logged_in("staff"): return redirect(url_for("home"))
    return render_template("staff.html", rooms=repository.getAllRooms())

@app.route("/staff/unavailable", methods=["POST"])
def mark_unavailable():
    if not logged_in("staff"): return redirect(url_for("home"))
    try:
        room = repository.getRoom(request.form["room_number"])
        start, end = parse_dt(request.form["start"]), parse_dt(request.form["end"])
        if room is None: raise ValueError
        ok, message = staff_portal.updateAvailability(room, start, end, request.form.get("reason", ""))
        flash(message, "success" if ok else "error")
    except (ValueError, KeyError):
        flash("Please check the room and date/time fields.", "error")
    return redirect(url_for("staff_home"))

@app.route("/staff/restore/<path:room_number>", methods=["POST"])
def restore(room_number):
    if not logged_in("staff"): return redirect(url_for("home"))
    room = repository.getRoom(room_number)
    if room:
        ok, message = staff_portal.updateAvailability(room, None, None, None)
        flash(message, "success" if ok else "error")
    return redirect(url_for("staff_home"))

if __name__ == "__main__":
    app.run(debug=True, port=5000)
