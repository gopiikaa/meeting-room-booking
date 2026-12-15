from functools import wraps
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from .models import MeetingRoom, Booking
from .forms import MeetingRoomForm, BookingForm


def admin_required(view_func):
    @wraps(view_func)
    @login_required
    def wrapper(request, *args, **kwargs):
        if not request.user.is_staff:
            return render(request, "access_denied.html", status=403)
        return view_func(request, *args, **kwargs)
    return wrapper


def home(request):
    rooms = MeetingRoom.objects.filter(is_available=True)[:6]
    return render(request, "home.html", {"rooms": rooms})


@login_required
def dashboard(request):
    if request.user.is_staff:
        bookings = Booking.objects.select_related("room", "user").all()
    else:
        bookings = Booking.objects.select_related("room").filter(user=request.user)
    query = request.GET.get("q", "").strip()
    if query:
        bookings = bookings.filter(
            Q(meeting_title__icontains=query) |
            Q(room__room_name__icontains=query) |
            Q(room__location__icontains=query)
        )
    return render(request, "bookings/dashboard.html", {
        "bookings": bookings,
        "room_count": MeetingRoom.objects.filter(is_available=True).count(),
        "booking_count": bookings.count(),
        "query": query,
    })


@login_required
def room_list(request):
    rooms = MeetingRoom.objects.all()
    query = request.GET.get("q", "").strip()
    if query:
        rooms = rooms.filter(Q(room_name__icontains=query) | Q(location__icontains=query) | Q(facilities__icontains=query))
    return render(request, "bookings/room_list.html", {"rooms": rooms, "query": query})


@admin_required
def room_create(request):
    form = MeetingRoomForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Meeting room added.")
        return redirect("room_list")
    return render(request, "bookings/room_form.html", {"form": form, "title": "Add Meeting Room"})


@admin_required
def room_update(request, pk):
    room = get_object_or_404(MeetingRoom, pk=pk)
    form = MeetingRoomForm(request.POST or None, instance=room)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Meeting room updated.")
        return redirect("room_list")
    return render(request, "bookings/room_form.html", {"form": form, "title": "Edit Meeting Room"})


@admin_required
def room_delete(request, pk):
    room = get_object_or_404(MeetingRoom, pk=pk)
    if request.method == "POST":
        try:
            room.delete()
            messages.success(request, "Meeting room deleted.")
        except Exception:
            messages.error(request, "Room cannot be deleted because bookings are linked to it.")
        return redirect("room_list")
    return render(request, "bookings/confirm_delete.html", {"object": room, "kind": "room"})


@login_required
def booking_list(request):
    if request.user.is_staff:
        bookings = Booking.objects.select_related("room", "user").all()
    else:
        bookings = Booking.objects.select_related("room").filter(user=request.user)
    return render(request, "bookings/booking_list.html", {"bookings": bookings})


@login_required
def booking_create(request):
    form = BookingForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        booking = form.save(commit=False)
        booking.user = request.user
        booking.save()
        messages.success(request, "Meeting room booked successfully.")
        return redirect("booking_list")
    return render(request, "bookings/booking_form.html", {"form": form, "title": "Book a Meeting Room"})


@login_required
def booking_update(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    if not request.user.is_staff and booking.user_id != request.user.id:
        return render(request, "access_denied.html", status=403)
    form = BookingForm(request.POST or None, instance=booking)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Booking updated.")
        return redirect("booking_list")
    return render(request, "bookings/booking_form.html", {"form": form, "title": "Edit Booking"})


@login_required
def booking_delete(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    if not request.user.is_staff and booking.user_id != request.user.id:
        return render(request, "access_denied.html", status=403)
    if request.method == "POST":
        booking.delete()
        messages.success(request, "Booking cancelled.")
        return redirect("booking_list")
    return render(request, "bookings/confirm_delete.html", {"object": booking, "kind": "booking"})
