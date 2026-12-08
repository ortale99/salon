from django import forms
from .models import Service


class AppointmentForm(forms.Form):
    name = forms.CharField(label="Full Name", max_length=100)
    phone = forms.CharField(label="Phone Number", max_length=20)

    service = forms.ModelChoiceField(
        queryset=Service.objects.all(),
        label="Select a Service"
    )

    date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'})
    )

    time = forms.TimeField(
        widget=forms.TimeInput(attrs={'type': 'time'})
    )