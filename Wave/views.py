from django.shortcuts import render, redirect
from .models import Appointment, Blog
from django.contrib import messages
from .models import Contact
from .forms import ContactForm
from .forms import AppointmentForm
from .models import Appointment
from .models import MedicalTestBooking
from .forms import DoctorAppointment
from .models import PatientUser, LoginActivity
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.contrib.auth import authenticate, login
from .forms import LoginForm
from django.utils import timezone
from .forms import SignUpForm
from .models import SignUp
from django.contrib import messages
 




# Home Page View
def home(request):
    blogs = Blog.objects.all()[:3]  # Fetch only 3 blog videos
    return render(request, 'home.html', { 'blogs': blogs})

def book_appointment_view(request):
    # your booking logic here
    return render(request, 'book_appointment.html')

# Book Appointment View
def book(request):
    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = AppointmentForm()
    return render(request, 'book_appointment.html', {'form': form})

# Book Medical Test View
# def lifecheck(request):
#     if request.method == "POST":
#         form = MedicalTestForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('home')
#     else:
#         form = MedicalTestForm()
#     return render(request, 'lifecheck.html', {'form': form})

# Contact Us View
def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')

# About Page View
def about(request):
    # doctors = Doctor.objects.all()
    return render(request, 'about.html')

# Clinical Services View
def clinical_services(request):
    return render(request, 'clinical_services.html')

# Blogs/Reviews Page View
def blog_review(request):
    blog = Blog.objects.all()
    return render(request, 'blog_review.html', {'blog': blog})

# LifeCheck Medical Tests View
# def lifecheck(request):
#     return render(request, 'lifecheck.html')

# def doctors(request):
#     return render(request, 'doctors.html')

#login view
from .models import LoginActivity
from django.utils import timezone

# def login_view(request):
#     if request.method == 'POST':
#         username = request.POST.get('username')
#         password = request.POST.get('password')

#         user = authenticate(request, username=username, password=password)
#         if user is not None:
#             login(request, user)
#             messages.success(request, f'Login successful. Welcome, {user.username}!')
#             LoginActivity.objects.create(user=user)
#             return redirect('dashboard')
#         else:
#             messages.error(request, 'Invalid credentials.')
#     return render(request, 'login.html')
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user_type = request.POST.get('user_type')  # 'patient' or 'admin'

        user = authenticate(request, username=username, password=password)
        if user is not None:
            # Check user type
            if user_type == 'admin' and user.is_staff:
                login(request, user)
                messages.success(request, f'Admin login successful. Welcome, {user.username}!')
                LoginActivity.objects.create(user=user)
                return redirect('admin_dashboard')  # Define your admin dashboard url

            elif user_type == 'patient' and not user.is_staff:
                login(request, user)
                messages.success(request, f'Patient login successful. Welcome, {user.username}!')
                LoginActivity.objects.create(user=user)
                return redirect('dashboard')  # Patient dashboard

            else:
                messages.error(request, "User type doesn't match your account.")
        else:
            messages.error(request, 'Invalid credentials.')

    return render(request, 'login.html')
@login_required
def dashboard_view(request):
    # Static content or basic data to render on the dashboard
    return render(request, 'dashboard.html', {
        'appointments': [],
        'test_count': 0,
        'prescriptions': [],
        'medical_conditions': [],
        'surgeries': [],
        'vaccinations': [],
    })


from django.contrib.auth import logout
from django.shortcuts import redirect

def custom_logout_view(request):
    logout(request)
    return redirect('login')

from django.shortcuts import render, redirect, get_object_or_404
from .models import Contact, Appointment, MedicalTestBooking, DoctorAppointment, LoginActivity

def admin_dashboard(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('login')

    context = {
        'doctors': DoctorAppointment.objects.all(),
        'appointments': Appointment.objects.all(),
        'medical_tests': MedicalTestBooking.objects.all(),
        'contacts': Contact.objects.all().order_by('-created_at'),
        'login_activities': LoginActivity.objects.all().order_by('-login_time'),
    }
    return render(request, 'admin_dashboard.html', context)

from django.contrib.auth import logout
from django.shortcuts import redirect

def custom_logout(request):
    logout(request)
    return redirect('login')


#edit Views
from django.shortcuts import render, get_object_or_404, redirect
from .models import Appointment, MedicalTestBooking, DoctorAppointment
from .forms import AppointmentForm, MedicalTestBookingForm, DoctorAppointmentForm

#from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Appointment, MedicalTestBooking, DoctorAppointment
from .forms import AppointmentForm, MedicalTestBookingForm, DoctorAppointmentForm

# Edit Appointment
# @login_required
def edit_appointment(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        form = AppointmentForm(request.POST, instance=appointment)
        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')
    else:
        form = AppointmentForm(instance=appointment)
    return render(request, 'edit_appointment.html', {'form': form, 'action': 'Edit'})

# Edit Medical Test Booking
# @login_required
def edit_medical_test(request, pk):
    medical_test = get_object_or_404(MedicalTestBooking, pk=pk)
    if request.method == 'POST':
        form = MedicalTestBookingForm(request.POST, instance=medical_test)
        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')
    else:
        form = MedicalTestBookingForm(instance=medical_test)
    return render(request, 'edit_medical_test.html', {'form': form, 'action': 'Edit'})


# Edit Doctor Appointment
# @login_required
def edit_doctor(request, pk):
    doctor = get_object_or_404(DoctorAppointment, pk=pk)
    if request.method == 'POST':
        form = DoctorAppointmentForm(request.POST, instance=doctor)
        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')
    else:
        form = DoctorAppointmentForm(instance=doctor)
    return render(request, 'edit_doctor_appointment.html', {'form': form, 'action': 'Edit'})

# Delete Views
def delete_doctor(request, pk):
    doctor = get_object_or_404(DoctorAppointment, pk=pk)
    if request.method == 'POST':
        doctor.delete()
        return redirect('admin_dashboard')
    return render(request, 'confirm_delete.html', {'object': doctor, 'type': 'Doctor'})

def delete_appointment(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        appointment.delete()
        return redirect('admin_dashboard')
    return render(request, 'confirm_delete.html', {'object': appointment, 'type': 'Appointment'})

def delete_medical_test(request, pk):
    medical_test = get_object_or_404(MedicalTestBooking, pk=pk)
    if request.method == 'POST':
        medical_test.delete()
        return redirect('admin_dashboard')
    return render(request, 'confirm_delete.html', {'object': medical_test, 'type': 'Medical Test'})

# User Signup View
from django.contrib.auth import get_user_model
User = get_user_model()

def signup_view(request):
    if request.method == 'POST':
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            fullname=fullname
        )
        user.save()
        return redirect('login')
    return render(request, 'signup.html')


# User Logout View

#contact admin
def home(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        # Save data to the database
        Contact.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        messages.success(request, "Your message has been submitted successfully!")

        return redirect('/')  # Redirect to home page or reload

    return render(request, 'home.html') 

#
from django.shortcuts import render
from django.contrib import messages
from .models import Appointment

def book_appointment(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        department = request.POST.get("department")
        date = request.POST.get("date")
        time = request.POST.get("time")

        # Save the appointment and pass it to the template
        appointment = Appointment.objects.create(
            name=name,
            email=email,
            phone=phone,
            department=department,
            date=date,
            time=time
        )

        messages.success(request, "✅ Your appointment has been booked successfully!")
        return render(request, "book_appointment.html", {'appointment': appointment})

    return render(request, "book_appointment.html")



from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import DoctorAppointmentForm
from .models import DoctorAppointment
import logging
logger = logging.getLogger(__name__)


from django.shortcuts import render, redirect
from .models import DoctorAppointment
from .forms import DoctorAppointmentForm

from django.shortcuts import render, redirect
from .forms import DoctorAppointmentForm
from .models import DoctorAppointment

from django.shortcuts import render, redirect
from .forms import DoctorAppointmentForm
from .models import DoctorAppointment

def doctor_list(request):
    form = DoctorAppointmentForm()

    if request.method == 'POST':
        form = DoctorAppointmentForm(request.POST)
        if form.is_valid():
            doctor = form.cleaned_data['doctor_name']
            patient = form.cleaned_data['patient_name']
            email = form.cleaned_data['patient_email']
            date = form.cleaned_data['date']
            time = form.cleaned_data['time']

            if DoctorAppointment.objects.filter(doctor_name=doctor, date=date, time=time).exists():
                request.session['doctor_name'] = doctor
                request.session['date'] = str(date)
                request.session['time'] = str(time)
                return redirect('slot_booked')  # You should define this template

            # Save appointment and store info in session
            form.save()
            request.session['doctor_name'] = doctor
            request.session['date'] = str(date)
            request.session['time'] = str(time)
            return redirect('success')  # Redirect to show receipt

    return render(request, 'doctor.html', {'form': form})

from django.shortcuts import render, redirect

def success_view(request):
    # get appointment info from session
    doctor_name = request.session.get('doctor_name')
    date = request.session.get('date')
    time = request.session.get('time')

    if not doctor_name or not date or not time:
        return redirect('doctor_list')  # or some fallback

    # Query the appointment object from DB (if you want full data)
    try:
        appointment = DoctorAppointment.objects.get(
            doctor_name=doctor_name,
            date=date,
            time=time
        )
    except DoctorAppointment.DoesNotExist:
        appointment = None

    return render(request, 'success.html', {
        'appointment': appointment  # Pass appointment here
    })


    return render(request, 'success.html', context)

def slot_booked(request):
    doctor_name = request.session.get('doctor_name')
    date = request.session.get('date')
    time = request.session.get('time')

    if not doctor_name or not date or not time:
        return redirect('doctor_list')

    context = {
        'doctor_name': doctor_name,
        'date': date,
        'time': time
    }

    return render(request, 'slot_booked.html', context)







from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import MedicalTestBookingForm
from .models import MedicalTestBooking



from django.shortcuts import render, redirect
from django.contrib import messages


from django.shortcuts import render, redirect
from django.contrib import messages
from .models import MedicalTestBooking

def lifecheck(request):
    if request.method == "POST":
        patientName = request.POST.get("patientName")
        contactNumber = request.POST.get("contactNumber")
        email = request.POST.get("email")
        testType = request.POST.get("testType") 

        payment_method = request.POST.get("payment_method")
        upi_id = request.POST.get("upi_id")
        card_number = request.POST.get("card_number")
        card_holder = request.POST.get("card_holder")
        card_expiry = request.POST.get("card_expiry")
        card_cvv = request.POST.get("card_cvv")
        appointmentDate = request.POST.get("appointmentDate")

        if not testType:
            messages.error(request, "Please select a test type.")
            return render(request, "lifecheck.html")

        booking = MedicalTestBooking.objects.create(
            patientName=patientName,
            contactNumber=contactNumber,
            email=email,
            payment_method=payment_method,
            upi_id=upi_id,
            card_number=card_number,
            card_holder=card_holder,
            card_expiry=card_expiry,
            card_cvv=card_cvv,
            appointmentDate=appointmentDate,
            testType=testType,
        )

        messages.success(request, "✅ Your test has been booked successfully!")
        return render(request, "lifecheck.html", {'booking': booking})

    return render(request, "lifecheck.html")







from django.shortcuts import render, get_object_or_404
from .models import DoctorAppointment

def appointment_receipt_view(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    patient = appointment.patient_name
    doctor = appointment.doctor_name
    return render(request, 'doctor.html', {
        'appointment': appointment,
        'doctor': doctor,
        'patient': patient
    })



