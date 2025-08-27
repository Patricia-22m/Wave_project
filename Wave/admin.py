from django.contrib import admin
from .models import Contact
from .models import Appointment
from .models import DoctorAppointment
from .models import MedicalTestBooking
from .models import LoginActivity
from .models import SignUp


# Register your models here.

#contact admin
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    search_fields = ('name', 'email', 'subject')
    list_filter = ('created_at',)

#appointment admin
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'department', 'date', 'time', 'created_at')  # Display these fields in the admin panel
    search_fields = ('name', 'email', 'phone', 'department')  # Enable search functionality
    list_filter = ('department', 'date')  # Add filters for department and date
    ordering = ('-created_at',)  # Order by most recently created appointments

    # Optionally, make fields read-only
    readonly_fields = ('created_at',)

#lifecheck admin

@admin.register(MedicalTestBooking)
class MedicalTestBookingAdmin(admin.ModelAdmin):
    list_display = ('patientName', 'testType', 'appointmentDate', 'payment_method', 'booked_at')
    list_filter = ('testType', 'payment_method', 'appointmentDate')
    search_fields = ('patientName', 'email', 'contactNumber')
    ordering =('-booked_at',)










# #payment admin
# @admin.register(Payment)
# class PaymentAdmin(admin.ModelAdmin):
#     list_display = ('payment_method', 'timestamp', 'upi_id', 'card_number', 'expiry')
#     search_fields = ('payment_method', 'upi_id', 'card_number')
#     list_filter = ('payment_status',) 
    
from django.contrib import admin
from .models import DoctorAppointment

@admin.register(DoctorAppointment)
class DoctorAppointmentAdmin(admin.ModelAdmin):
    list_display = ('doctor_name', 'patient_name', 'patient_email', 'date', 'time', 'submitted_at')
    list_filter = ('doctor_name', 'date')
    search_fields = ('patient_name', 'patient_email')




#login admin
from django.contrib import admin
from .models import LoginActivity

@admin.register(LoginActivity)
class LoginActivityAdmin(admin.ModelAdmin):
    list_display = ('user', 'login_time')  # Match real field names

                    
#signup admin
@admin.register(SignUp)
class PatientsAdmin(admin.ModelAdmin):
    list_display = ('fullname', 'email', 'username')
    search_fields = ('fullname', 'email', 'username')
    list_filter = ('email',)

