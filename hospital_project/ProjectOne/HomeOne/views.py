from django.shortcuts import render
from .models import Departments,Doctor,Booking
from .forms import BookingForm

# from django.http import HttpResponse

# Create your views here.

# def index(request):
#     return HttpResponse('hellow index!!')

def index(request):
    return render(request,'index.html')

def home(request):
    bookings = Booking.objects.all()
    doctors = Doctor.objects.all()

    # Filter by doctor
    doctor_id = request.GET.get('doctor')
    booking_date = request.GET.get('date')

    if doctor_id and doctor_id != "":
        bookings = bookings.filter(doc_name_id=doctor_id)
    if booking_date and booking_date != "":
        bookings = bookings.filter(booking_date=booking_date)

    context = {
        'bookings': bookings,
        'doctors': doctors,
        'selected_doctor': doctor_id,
        'selected_date': booking_date,
    }
    return render(request, 'home.html', context)

def about(request):
    return render(request,'about.html')

def booking(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "home.html")
    else:
        form = BookingForm()

    return render(request, "booking.html", {'form': form})


def doctors(request):
    dict_docs ={
        'doctors':Doctor.objects.all()
    }
    return render(request,'doctors.html',dict_docs)

def contact(request):
    return render(request,'contact.html')

def department(request):
    dict_dept = {
        'dept':Departments.objects.all()
    }
    return render(request,'department.html',dict_dept)