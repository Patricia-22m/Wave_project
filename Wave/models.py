
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator, RegexValidator
from django.utils import timezone
import datetime
from django.contrib.auth.models import User
from django.conf import settings 


# Appointment Booking Model
# class Appointment(models.Model):
#     DEPARTMENT_CHOICES = [
#         ('Cardiology', 'Cardiology'),
#         ('Neurology', 'Neurology'),
#         ('Orthopedics', 'Orthopedics'),
#         ('Pediatrics', 'Pediatrics'),                                        
#         ('General Medicine', 'General Medicine'),
#     ]
#     name = models.CharField(max_length=100)
#     email = models.EmailField()
#     department = models.CharField(max_length=50, choices=DEPARTMENT_CHOICES)
#     phone = models.CharField(
#         max_length=15,
#         validators=[RegexValidator(regex=r'^\+?1?\d{9,15}$', message="Enter a valid phone number.")]
#     )
#     date = models.DateField()
#     time = models.TimeField()

#     created_at = models.DateTimeField(auto_now_add=True)  # Track when an appointment is booked

#     def __str__(self):
#         return f"{self.name} - {self.department}"

#     class Meta:
#         verbose_name_plural = "Appointments"


from django.db import models
from django.core.validators import RegexValidator

# Medical Test Booking Model
from django.db import models
from django.utils import timezone

class MedicalTestBooking(models.Model):
    PAYMENT_CHOICES = [
        ('Cash', 'Cash'),
        ('UPI', 'UPI'),
        ('Credit', 'Credit Card'),
        ('Debit', 'Debit Card'),
    ]

    patientName = models.CharField(max_length=100)
    contactNumber = models.CharField(max_length=10)
    email = models.EmailField()
    testType = models.CharField(max_length=100)
    
    payment_method = models.CharField(max_length=10, choices=PAYMENT_CHOICES)
    upi_id = models.CharField(max_length=50, blank=True, null=True)

    card_number = models.CharField(max_length=16, blank=True, null=True)
    card_holder = models.CharField(max_length=100, blank=True, null=True)
    card_expiry = models.CharField(max_length=7, blank=True, null=True)  # MM/YYYY
    card_cvv = models.CharField(max_length=4, blank=True, null=True)

    appointmentDate = models.DateTimeField()
    booked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        if self.appointmentDate:
            return f"{self.patientName} - Appointment on {self.appointmentDate.strftime('%Y-%m-%d %H:%M')}"
        else:
            return f"{self.patientName} - Appointment (No appointment date)"

    



# Contact Form Model
class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=255)
    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)  # Track when message is sent

    def __str__(self):
        return self.subject

    class Meta:
        verbose_name_plural = "Contact Messages"


# Doctor Model
# class Doctor(models.Model):
#     name = models.CharField(max_length=100)
#     department = models.CharField(max_length=100)
#     image = models.ImageField(upload_to='doctors/')
#     facebook = models.URLField(blank=True)
#     twitter = models.URLField(blank=True)
#     instagram = models.URLField(blank=True)

#     def __str__(self):
#         return self.name

#     class Meta:
#         verbose_name_plural = "Doctors"


# Blog Model
class Blog(models.Model):
    title = models.CharField(max_length=200)
    video = models.URLField()
    image = models.ImageField(upload_to='blogs/')
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],  # Restrict rating between 1 to 5
        default=5
    )
    created_at = models.DateTimeField(auto_now_add=True)  # Track when blog is added

    def __str__(self):
        return self.title

    class Meta:
        verbose_name_plural = "Blogs"

#contact admin
class Contact(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    subject = models.CharField(max_length=255)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)  # Stores the submission time

    def __str__(self):
        return self.name

#appointment admin
class Appointment(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    department = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.department} ({self.date} {self.time})"

# #lifecheck admin
# class MedicalTestBooking(models.Model):
#     patient_name = models.CharField(max_length=255)
#     contact_number = models.CharField(max_length=10)
#     email = models.EmailField()
#     test_type = models.CharField(max_length=255)
#     appointment_date = models.DateField()
#     appointment_time = models.TimeField()
#     payment_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

#     def __str__(self):
#         return f"{self.patient_name} - {self.test_type}"
    
# #payment models
# class Payment(models.Model):
#     payment_method = models.CharField(max_length=50)
#     upi_id = models.CharField(max_length=100, blank=True, null=True)
#     card_number = models.CharField(max_length=16, blank=True, null=True)
#     expiry = models.CharField(max_length=5, blank=True, null=True)
#     cvv = models.CharField(max_length=4)
#     timestamp = models.DateTimeField(auto_now_add=True)

#     # ✅ Define payment_status here
#     payment_status = models.CharField(
#         max_length=20,
#         choices=[
#             ('Paid', 'Paid'),
#             ('Pending', 'Pending')
#         ]
#     )

#     def __str__(self):
#         return f"{self.payment_method} - {self.payment_status}"
    
#doctor appointment
# class DoctorProfile(models.Model):
#     name = models.CharField(max_length=255)
#     specialty = models.CharField(max_length=255)
#     qualifications = models.CharField(max_length=255)
#     experience = models.CharField(max_length=255)
#     languages = models.CharField(max_length=255)
#     bio = models.TextField()

#     def __str__(self):
#         return self.name

# class PatientAppointment(models.Model):
#     doctor = models.ForeignKey(DoctorProfile, on_delete=models.CASCADE)
#     patient_fullname = models.CharField(max_length=100)
#     patient_email = models.EmailField()
#     appointment_day = models.DateField()
#     appointment_hour = models.TimeField()

#     class Meta:
#         unique_together = ('doctor', 'appointment_day', 'appointment_hour')

#     def __str__(self):
#         return f"{self.patient_fullname} with {self.doctor.name} on {self.appointment_day} at {self.appointment_hour}"

#login models
class PatientUser(models.Model):
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=128)

    def __str__(self):
        return self.username



from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

from django.conf import settings

class LoginActivity(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    login_time = models.DateTimeField(default=timezone.now)
    logout_time = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.login_time.strftime('%Y-%m-%d %H:%M:%S')}"

from django.db import models
from django.conf import settings  # Import settings to reference the custom user model

class MedicalHistory(models.Model):
    TYPE_CHOICES = [
        ('Appointment', 'Appointment'),
        ('Test', 'Test'),
        ('Prescription', 'Prescription'),
        ('Condition', 'Condition'),
        ('Surgery', 'Surgery'),
        ('Vaccination', 'Vaccination'),
    ]

    patient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)  # Updated to use AUTH_USER_MODEL
    date = models.DateField()
    type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    description = models.TextField()
    status = models.CharField(max_length=50)

    def __str__(self):
        return f'{self.type} on {self.date}'

    class Meta:
        ordering = ['-date']



#signup models
from django.contrib.auth.models import AbstractUser
from django.db import models

class SignUp(AbstractUser):
    fullname = models.CharField(max_length=100)
    
    def __str__(self):
        return self.username
    
from django.db import models

# class DoctorAppointment(models.Model):
#     doctor_name = models.CharField(max_length=100)
#     patient_name = models.CharField(max_length=100)
#     patient_email = models.EmailField()
#     date = models.DateField()
#     time = models.TimeField()
#     submitted_at = models.DateTimeField(auto_now_add=True)  # Automatically set on creation

#     class Meta:
#         unique_together = ('doctor_name', 'date', 'time')

#     def __str__(self):
#         return f'{self.doctor_name} - {self.date} {self.time}'
from django.db import models

from django.db import models

class DoctorAppointment(models.Model):
    doctor_name = models.CharField(max_length=100)
    patient_name = models.CharField(max_length=100)
    patient_email = models.EmailField()
    date = models.DateField()
    time = models.TimeField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['doctor_name', 'date', 'time'], name='unique_appointment_slot')
        ]
        verbose_name_plural = "Doctor Appointments"

    def __str__(self):
        return f'{self.doctor_name} - {self.date} {self.time}'


