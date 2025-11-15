from django.shortcuts import render, redirect
from django.contrib import messages
from django.db import transaction
from .models import Student, Teacher, Course
from .forms import StudentRegistrationForm

def home(request):
    context = {
        'student_count': Student.objects.count(),
        'teacher_count': Teacher.objects.count(),
        'course_count': Course.objects.count(),
    }
    return render(request, 'home.html', context)

def contact(request):
    return render(request, 'contact.html')

def register(request):
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            try:
                # Save the student data
                student = form.save()
                
                # Print confirmation to console
                print("=" * 50)
                print("STUDENT REGISTRATION SUCCESSFUL!")
                print(f"Name: {student.name}")
                print(f"Email: {student.email}")
                print(f"Department: {student.department}")
                print(f"Course: {student.course.title}")
                print(f"Student ID: {student.id}")
                print("=" * 50)
                
                messages.success(request, f'Congratulations {student.name}! Your registration was successful. Welcome to EduSmart Campus!')
                return redirect('home')
                
            except Exception as e:
                print(f"Error saving student: {e}")
                messages.error(request, 'There was an error saving your registration. Please try again.')
        else:
            print("Form errors:", form.errors)
            messages.error(request, 'Please correct the errors below.')
    else:
        form = StudentRegistrationForm()
    
    return render(request, 'register.html', {'form': form})