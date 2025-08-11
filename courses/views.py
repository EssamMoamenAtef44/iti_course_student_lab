from django.shortcuts import render, redirect
from django.contrib import messages
from django.views.generic import CreateView
from django.urls import reverse_lazy
from .models import Student, Course
from .forms import StudentRegistrationForm


def student_registration(request):
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(request, f'Student {student.name} has been successfully registered for {student.course.name}!')
            return redirect('student_registration_success', student_id=student.id)
    else:
        form = StudentRegistrationForm()
    
    context = {
        'form': form,
        'courses': Course.objects.all(),
    }
    return render(request, 'courses/student_registration.html', context)


def student_registration_success(request, student_id):
    try:
        student = Student.objects.get(id=student_id)
        context = {
            'student': student,
        }
        return render(request, 'courses/registration_success.html', context)
    except Student.DoesNotExist:
        messages.error(request, 'Student not found.')
        return redirect('student_registration')


def course_list(request):
    courses = Course.objects.all()
    context = {
        'courses': courses,
    }
    return render(request, 'courses/course_list.html', context)


def student_list(request):
    students = Student.objects.select_related('course').all()
    context = {
        'students': students,
    }
    return render(request, 'courses/student_list.html', context)
