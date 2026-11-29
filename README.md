
# SUU Study Room Booking System

A Python application that allows SUU students to view available study rooms, make reservations, and manage their upcoming reservations. Library staff can manage room availability.

## Requirements

- Python 3.10 or newer
- No additional Python packages are required.

## Installation and Setup

1. Clone the GitHub repository:

   ```bash
   git clone https://github.com/dareenmahmoud20/campus-study-room-booking.git
   ```

2. Open the project folder:

   ```bash
   cd campus-study-room-booking
   ```

3. Create a virtual environment:

   ```bash
   python3 -m venv .venv
   ```

4. Activate the virtual environment on macOS or Linux:

   ```bash
   source .venv/bin/activate
   ```

   On Windows, use:

   ```bash
   .venv\Scripts\activate
   ```

## Running the Application

After activating the virtual environment, run:

```bash
python main.py
```

Follow the instructions displayed in the terminal to use the application.

## Implemented Features

- View study rooms and their capacities.
- Search for available rooms using a selected date and time.
- Create and confirm study room reservations.
- Enforce the maximum two-hour reservation duration.
- Require reservations to be made at least two hours in advance.
- Prevent reservations more than 14 days in advance.
- Apply the prototype's 8:00 AM–10:00 PM booking hours.
- Recheck room availability before confirming a reservation.
- Prevent overlapping confirmed reservations.
- View and cancel upcoming reservations.
- Allow library staff to mark rooms unavailable with a reason.
- Allow library staff to restore room availability.

## Demonstration Accounts

- Student: A demonstration student is created automatically.
- Library staff ID: `ST001`.

Authentication is simulated for this classroom prototype.

## Project Structure

The project is organized into components following the development view in Assignment 3.

- `student_portal/`
- `library_staff_portal/`
- `reservation_service/`
- `booking_policy_service/`
- `room_catalog/`
- `availability_management/`
- `study_room_repository/`
- `docs/`

## Prototype Limitations

- Data is stored in memory and resets when the application exits.
- The repository uses in-memory storage rather than a database.
- The application is a single-process classroom prototype and does not implement database transactions or concurrency control.
- Student and staff authentication are demonstrations, not production security.
