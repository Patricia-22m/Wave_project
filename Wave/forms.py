from django import forms
from .models import Appointment, MedicalTestBooking, ContactMessage
from .models import Contact
from .models import Appointment
from .models import DoctorAppointment
# from .models import PatientAppointment
from .models import MedicalTestBooking 
from .models import PatientUser 
from .models import SignUp
from django.core.exceptions import ValidationError
import re

# Appointment Form
# class AppointmentForm(forms.ModelForm):
#     class Meta:
#         model = PatientAppointment
#         fields = ['patient_fullname', 'patient_email', 'appointment_day', 'appointment_hour']
#         widgets = {
#             'appointment_day': forms.DateInput(attrs={'type': 'date'}),
#             'appointment_hour': forms.TimeInput(attrs={'type': 'time'}),
#         }

#     def clean_patient_fullname(self):
#         name = self.cleaned_data.get('patient_fullname')
#         if not all(x.isalpha() or x.isspace() for x in name):
#             raise ValidationError("Name must contain only letters and spaces.")
#         if len(name.strip()) < 5:
#             raise ValidationError("Full name must be at least 5 characters long.")
#         return name

#     def clean_patient_email(self):
#         email = self.cleaned_data.get('patient_email')
#         if not email:
#             raise ValidationError("Email is required.")
#         return email

#     def clean(self):
#         cleaned_data = super().clean()
#         date = cleaned_data.get('appointment_day')
#         time = cleaned_data.get('appointment_hour')
#         if not date or not time:
#             raise ValidationError("Both date and time must be selected.")
#         return cleaned_data

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = DoctorAppointment
        fields = ['doctor_name', 'patient_name', 'patient_email', 'date', 'time']
        widgets = {
            'doctor_name': forms.HiddenInput(),
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),
            }
        
# Medical Test Booking Form
from django import forms
from .models import MedicalTestBooking
from django.core.exceptions import ValidationError
from django.utils import timezone





from django import forms
from django.core.exceptions import ValidationError
from django.utils import timezone
from .models import MedicalTestBooking

class MedicalTestBookingForm(forms.ModelForm):

    class Meta:
        model = MedicalTestBooking
        fields = [
            'patientName', 'contactNumber', 'testType','email', 'payment_method',
            'upi_id', 'card_number', 'card_holder', 'card_expiry', 'card_cvv', 'appointmentDate'
        ]
        widgets = {
            'appointmentDate': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        
        payment_method = cleaned_data.get("payment_method")

        # Validate payment info based on method
        if payment_method == "UPI":
            upi_id = cleaned_data.get("upi_id")
            if not upi_id:
                raise ValidationError("Please enter your UPI ID for UPI payments.")
        elif payment_method in ("Credit", "Debit"):
            card_number = cleaned_data.get("card_number")
            card_holder = cleaned_data.get("card_holder")
            card_expiry = cleaned_data.get("card_expiry")
            card_cvv = cleaned_data.get("card_cvv")

            if not all([card_number, card_holder, card_expiry, card_cvv]):
                raise ValidationError("Please fill in all card details for card payments.")
            if len(card_number) != 16 or not card_number.isdigit():
                raise ValidationError("Card number must be 16 digits.")
            if len(card_cvv) not in [3, 4] or not card_cvv.isdigit():
                raise ValidationError("Invalid CVV.")
            # Optional: Add expiry date format check here

        # Validate appointmentDate not in the past
        appointmentDate = cleaned_data.get("appointmentDate")
        if appointmentDate and appointmentDate < timezone.now():
            raise ValidationError("Appointment date and time cannot be in the past.")

        return cleaned_data


# Contact Form
class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Your Name', 'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Your Email', 'class': 'form-control'}),
            'subject': forms.TextInput(attrs={'placeholder': 'Subject', 'class': 'form-control'}),
            'message': forms.Textarea(attrs={'placeholder': 'Your Message', 'class': 'form-control', 'rows': 4}),
        }

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if not name or len(name) < 2:
            raise ValidationError("Name must be at least 2 characters.")
        return name

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email:
            raise ValidationError("Valid email is required.")
        return email

    def clean_subject(self):
        subject = self.cleaned_data.get('subject')
        if len(subject) < 3:
            raise ValidationError("Subject must be at least 3 characters.")
        return subject

    def clean_message(self):
        message = self.cleaned_data.get('message')
        if len(message) < 10:
            raise ValidationError("Message must be at least 10 characters long.")
        return message


#contact admin
class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Your Name', 'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Your Email', 'class': 'form-control'}),
            'subject': forms.TextInput(attrs={'placeholder': 'Subject', 'class': 'form-control'}),
            'message': forms.Textarea(attrs={'placeholder': 'Your Message', 'class': 'form-control', 'rows': 4}),
        }

#appointment admin
class AppointmentForm(forms.ModelForm):
    date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    class Meta:
        model = Appointment
        fields = ['name', 'email', 'department', 'phone', 'date', 'time']



# #lifecheck admin
# class  LifeCheckBookingForm(forms.ModelForm):
#     class Meta:
#         model = MedicalTestBooking
#         fields = ['patient_name', 'contact_number', 'email', 'test_type', 'appointment_date']

# #payment forms
# class CashPaymentForm(forms.ModelForm):
#     class Meta:
#         model = Payment
#         fields = ['payment_method']
#         widgets = {
#             'payment_method': forms.HiddenInput(),
#         }

# class UPIPaymentForm(forms.ModelForm):
#     class Meta:
#         model = Payment
#         fields = ['payment_method', 'upi_id']
#         widgets = {
#             'payment_method': forms.HiddenInput(),
#         }

# class CardPaymentForm(forms.ModelForm):
#     class Meta:
#         model = Payment
#         fields = ['payment_method', 'card_number', 'expiry', 'cvv']
#         widgets = {
#             'payment_method': forms.HiddenInput(),
#             'expiry': forms.DateInput(attrs={'type': 'month'}),
#         }
    
#login forms
class LoginForm(forms.Form):  # Or forms.ModelForm if using a model
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)

# #sign up forms
from django import forms
from django.core.exceptions import ValidationError
from .models import SignUp  # Ensure this model exists

class SignUpForm(forms.ModelForm):
    username = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Username'})
    )
    fullname = forms.CharField(
        max_length=255,
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Full Name'})
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'placeholder': 'Email Address'})
    )
    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Password'}),
        required=True,
        min_length=8
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Confirm Password'}),
        required=True
    )

    class Meta:
        model = SignUp
        fields = ['username', 'fullname', 'email']

    # Custom validations
    def clean_username(self):
        username = self.cleaned_data.get('username')
        if len(username) < 5:
            raise ValidationError('Username must be at least 5 characters long.')
        if SignUp.objects.filter(username=username).exists():
            raise ValidationError('Username already exists.')
        return username

    def clean_fullname(self):
        fullname = self.cleaned_data.get('fullname')
        if not all(x.isalpha() or x.isspace() for x in fullname):
            raise ValidationError('Full name must only contain letters and spaces.')
        if len(fullname.strip().split()) < 2:
            raise ValidationError('Please enter your full name (at least two words).')
        return fullname

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if SignUp.objects.filter(email=email).exists():
            raise ValidationError('Email address already exists.')
        return email

    def clean_password1(self):
        password1 = self.cleaned_data.get('password1')
        if len(password1) < 8:
            raise ValidationError('Password must be at least 8 characters long.')
        if not any(char.isdigit() for char in password1):
            raise ValidationError('Password must contain at least one number.')
        if not any(char.isalpha() for char in password1):
            raise ValidationError('Password must contain at least one letter.')
        return password1

    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get('password1')
        password2 = cleaned_data.get('password2')

        if password1 and password2 and password1 != password2:
            self.add_error('password2', 'Passwords do not match.')

        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.password = self.cleaned_data['password1']  # Not hashed (for demo only)
        if commit:
            user.save()
        return user

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if not re.match("^[A-Za-z ]+$", name):
            raise forms.ValidationError("Name must contain only letters and spaces.")
        return name

    def clean_feedback(self):
        feedback = self.cleaned_data.get('feedback')
        if len(feedback.strip()) < 10:
            raise forms.ValidationError("Feedback must be at least 10 characters long.")
        return feedback

    def clean_rating(self):
        rating = self.cleaned_data.get('rating')
        if not rating:
            raise forms.ValidationError("Please select a rating.")
        return rating

# from django import forms
# from .models import DoctorAppointment

# class DoctorAppointmentForm(forms.ModelForm):
#     class Meta:
#         model = DoctorAppointment
#         fields = ['doctor_name', 'patient_name', 'patient_email', 'date', 'time']

#         widgets = {
#             'doctor_name': forms.HiddenInput(),
#             'date': forms.DateInput(attrs={'type': 'date'}),
#             'time': forms.TimeInput(attrs={'type': 'time'}),
#         }
from django import forms
from django.core.exceptions import ValidationError
from django.utils import timezone
from .models import DoctorAppointment

from django import forms
from django.core.exceptions import ValidationError
from django.utils import timezone
from .models import DoctorAppointment

class DoctorAppointmentForm(forms.ModelForm):
    
    class Meta:
        model = DoctorAppointment
        fields = ['doctor_name', 'patient_name', 'patient_email', 'date', 'time']
        widgets = {
            'doctor_name': forms.HiddenInput(),
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),
        }

    def clean_date(self):
        date = self.cleaned_data.get('date')
        if date and date < timezone.localdate():
            raise ValidationError("Appointment date must be today or in the future.")
        return date

    def clean_time(self):
        time = self.cleaned_data.get('time')
        if time:
            start_time = timezone.datetime.strptime("09:00", "%H:%M").time()
            end_time = timezone.datetime.strptime("17:00", "%H:%M").time()
            if time < start_time or time > end_time:
                raise ValidationError("Appointment time must be between 09:00 and 17:00.")
        return time

    def clean_patient_email(self):
        email = self.cleaned_data.get('patient_email')
        # The built-in EmailField already validates format, so this is optional
        if email and not forms.EmailField().clean(email):
            raise ValidationError("Enter a valid email address.")
        return email

