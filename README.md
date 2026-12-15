# MeetSpace – Meeting Room Booking System

## Purpose
A Django full-stack application for managing meeting rooms and reservations.

## Requirements
- Python 3
- Django
- SQLite (included with Python)

## Setup
1. Activate the virtual environment.
2. Install Django if needed: `python -m pip install django`
3. Run migrations:
   `python manage.py makemigrations bookings`
   `python manage.py migrate`
4. Create an administrator:
   `python manage.py createsuperuser`
5. Start the server:
   `python manage.py runserver`

Open http://127.0.0.1:8000/

## Roles
- Normal users register through the website and manage their own bookings.
- Admin users are Django staff/superusers. They can add, edit and delete rooms and view/manage all bookings.
- To promote an existing user, use Django admin and enable `Staff status`.

## Main features
- Registration, login and logout
- Meeting room management for administrators
- Booking creation, listing, editing and cancellation
- User-specific booking access
- Search and filtering
- Validation against past dates, invalid time ranges and overlapping room bookings
- SQLite database and Django ORM

## Submission note
Change the development SECRET_KEY and DEBUG/ALLOWED_HOSTS settings before any real deployment. Do not publish credentials.
