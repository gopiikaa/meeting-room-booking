from django.conf import settings
from django.db import models


class MeetingRoom(models.Model):
    room_name = models.CharField(max_length=100, unique=True)
    location = models.CharField(max_length=150)
    capacity = models.PositiveIntegerField()
    facilities = models.TextField(blank=True)
    is_available = models.BooleanField(default=True)

    class Meta:
        ordering = ["room_name"]

    def __str__(self):
        return self.room_name


class Booking(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="room_bookings")
    room = models.ForeignKey(MeetingRoom, on_delete=models.PROTECT, related_name="bookings")
    meeting_title = models.CharField(max_length=150)
    meeting_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    purpose = models.TextField(blank=True)
    attendees = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-meeting_date", "start_time"]

    def __str__(self):
        return f"{self.meeting_title} - {self.room.room_name}"
