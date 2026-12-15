from django import forms
from django.utils import timezone
from .models import MeetingRoom, Booking


class MeetingRoomForm(forms.ModelForm):
    class Meta:
        model = MeetingRoom
        fields = ["room_name", "location", "capacity", "facilities", "is_available"]
        widgets = {"facilities": forms.Textarea(attrs={"rows": 3})}


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ["room", "meeting_title", "meeting_date", "start_time", "end_time", "purpose"]
        widgets = {
            "meeting_date": forms.DateInput(attrs={"type": "date"}),
            "start_time": forms.TimeInput(attrs={"type": "time"}),
            "end_time": forms.TimeInput(attrs={"type": "time"}),
            "purpose": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["room"].queryset = MeetingRoom.objects.filter(is_available=True)

    def clean(self):
        cleaned = super().clean()
        room = cleaned.get("room")
        date = cleaned.get("meeting_date")
        start = cleaned.get("start_time")
        end = cleaned.get("end_time")

        if date and date < timezone.localdate():
            self.add_error("meeting_date", "Booking date cannot be in the past.")
        if start and end and start >= end:
            self.add_error("end_time", "End time must be later than start time.")

        if room and date and start and end and start < end:
            conflicts = Booking.objects.filter(
                room=room, meeting_date=date,
                start_time__lt=end, end_time__gt=start
            )
            if self.instance.pk:
                conflicts = conflicts.exclude(pk=self.instance.pk)
            if conflicts.exists():
                self.add_error(None, "This room is already booked during the selected time.")
        return cleaned
