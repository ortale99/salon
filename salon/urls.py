from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("cancel/<int:appointment_id>/",
         views.cancel_appointment, name="cancel_appointment"),
]
