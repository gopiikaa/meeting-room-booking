from django.contrib import admin
from django.urls import path, include
from bookings import views as booking_views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", booking_views.home, name="home"),
    path("accounts/", include("accounts.urls")),
    path("", include("bookings.urls")),
]
