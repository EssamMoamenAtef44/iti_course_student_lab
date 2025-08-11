from django.urls import path
from . import views

app_name = 'courses'

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('students/', views.student_list, name='student_list'),
    path('register/', views.student_registration, name='student_registration'),
    path('register/success/<int:student_id>/', views.student_registration_success, name='student_registration_success'),
]
