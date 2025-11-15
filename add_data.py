import os
import django
import sys

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_management_system.settings')
django.setup()

from core.models import Course, Teacher, Student

def create_sample_data():
    print("Creating sample data...")
    
    # Create courses
    courses_data = [
        {'title': 'B.Tech Computer Science', 'description': '4-year Computer Science Engineering program'},
        {'title': 'B.Tech Artificial Intelligence', 'description': '4-year AI & Machine Learning program'},
        {'title': 'B.Tech Information Technology', 'description': '4-year Information Technology program'},
        {'title': 'B.Tech Electronics & Communication', 'description': '4-year Electronics Engineering program'},
        {'title': 'B.Tech Mechanical Engineering', 'description': '4-year Mechanical Engineering program'},
        {'title': 'B.Tech Civil Engineering', 'description': '4-year Civil Engineering program'},
    ]
    
    courses = []
    for data in courses_data:
        course, created = Course.objects.get_or_create(title=data['title'], defaults=data)
        courses.append(course)
        if created:
            print(f"Created course: {data['title']}")
    
    # Create teachers
    teachers_data = [
        {'name': 'Dr. Rajesh Kumar', 'email': 'rajesh@edusmart.edu', 'specialization': 'Computer Science'},
        {'name': 'Dr. Priya Sharma', 'email': 'priya@edusmart.edu', 'specialization': 'Artificial Intelligence'},
        {'name': 'Dr. Michael Chen', 'email': 'michael@edusmart.edu', 'specialization': 'Data Science'},
        {'name': 'Dr. Anjali Patel', 'email': 'anjali@edusmart.edu', 'specialization': 'Electronics'},
    ]
    
    for data in teachers_data:
        teacher, created = Teacher.objects.get_or_create(email=data['email'], defaults=data)
        if created:
            # Assign some courses to teacher
            teacher.courses.set(courses[:2])  # Assign first 2 courses
            print(f"Created teacher: {data['name']}")
    
    print("\nSample data created successfully!")
    print(f"Total Courses: {Course.objects.count()}")
    print(f"Total Teachers: {Teacher.objects.count()}")
    print(f"Total Students: {Student.objects.count()}")

if __name__ == "__main__":
    create_sample_data()