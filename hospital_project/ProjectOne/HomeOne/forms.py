from django import forms
from .models import Booking

class BookingForm(forms.ModelForm):
    p_email = forms.EmailField(required=False)
    class Meta:
        model = Booking
        fields = '__all__'
        labels = {
            'p_name': 'Patient Name',
            'p_phone': 'Patient Phone',
            'p_email': 'Patient Email',
            'doc_name': 'Doctor Name',
            'booking_date': 'Booking Date',
            'booking_time': 'Booking Time',
        }
        widgets = {
            'p_name': forms.TextInput(attrs={'placeholder': 'Enter your full name', 'class': 'form-control'}),
            'p_phone': forms.TextInput(attrs={'placeholder': 'Enter phone number', 'class': 'form-control'}),
            'p_email': forms.EmailInput(attrs={'placeholder': 'Enter email (optional)', 'class': 'form-control'}),
            'booking_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control', 'placeholder': 'SYYYY-MM-DD'}),
            'booking_time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control', 'placeholder': 'HH:MM'}),
        }