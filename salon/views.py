from django.shortcuts import render, redirect
from .models import Customer, Service, Appointment
from .forms import AppointmentForm


def home(request):
    if request.method == "POST":
        form = AppointmentForm(request.POST)

        if form.is_valid():
            customer, created = Customer.objects.get_or_create(
                name=form.cleaned_data["name"],
                phone=form.cleaned_data["phone"]
            )

            Appointment.objects.create(
                customer=customer,
                service=form.cleaned_data["service"],
                date=form.cleaned_data["date"],
                time=form.cleaned_data["time"]
            )

            return redirect("home")

    else:
        form = AppointmentForm()

    appointments = Appointment.objects.all().order_by("date", "time")

    return render(request, "home.html", {
        "form": form,
        "appointments": appointments
    })


def cancel_appointment(request, appointment_id):
    if request.method == "POST":
        Appointment.objects.filter(id=appointment_id).delete()

    return redirect("home")