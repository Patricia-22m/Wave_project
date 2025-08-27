from django.urls import path
from  . import views
from .views import home
from .views import book_appointment
from .views import lifecheck
from .views import login_view
from .views import signup_view
from django.contrib.auth.views import LogoutView
from .views import custom_logout_view

urlpatterns = [
    path('', views.home, name='home'),
    path("", home, name="home"),
    # path('doctor_list/', views.doctor_list_view, name='doctor_list'),
    path('book/', views.book_appointment_view, name='book'),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('clinical-services/', views.clinical_services, name='clinical_services'),
    path('blog-review/', views.blog_review, name='blog_review'),
    path('life-check/', views.lifecheck, name='lifecheck'),
    path('book-appointment/', book_appointment, name='book_appointment'),
    path('doctor/', views.doctor_list, name='doctor_list'),
    path('slot-booked/', views.slot_booked, name='slot_booked'),
    path('success/', views.success_view, name='success'),
    path('appointment/receipt/<int:appointment_id>/', views.appointment_receipt_view, name='appointment_receipt'),
    path('lifecheck/', lifecheck, name='lifecheck'),
    path('logout/', custom_logout_view, name='logout'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    #edit Urls
    path('edit-appointment/<int:pk>/', views.edit_appointment, name='edit_appointment'),
    path('edit-medical-test/<int:pk>/', views.edit_medical_test, name='edit_medical_test'),
    path('edit-doctor/<int:pk>/', views.edit_doctor, name='edit_doctor'),

    
    # Delete URLs
    path('doctor/delete/<int:pk>/', views.delete_doctor, name='delete_doctor'),
    path('appointment/delete/<int:pk>/', views.delete_appointment, name='delete_appointment'),
    path('medical-test/delete/<int:pk>/', views.delete_medical_test, name='delete_medical_test'),
    path('dashboard/', views.dashboard_view, name='dashboard'), 
    path('login/', views.login_view, name='login'),
    path('signup/', signup_view, name='signup'),
    
]