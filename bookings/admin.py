from django.contrib import admin
from .models import MeetingRoom, Booking

@admin.register(MeetingRoom)
class MeetingRoomAdmin(admin.ModelAdmin):
    list_display = ("room_name", "location", "capacity", "is_available")
    search_fields = ("room_name", "location")

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("meeting_title", "room", "user", "meeting_date", "start_time", "end_time")
    list_filter = ("meeting_date", "room")
    search_fields = ("meeting_title", "user__username", "room__room_name")
