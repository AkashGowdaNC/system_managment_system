from django.db import models

class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    
    def __str__(self):
        return self.title

class Teacher(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    specialization = models.CharField(max_length=100)
    courses = models.ManyToManyField(Course, related_name='teachers')
    
    def __str__(self):
        return self.name

class Student(models.Model):
    DEPARTMENT_CHOICES = [
        ('CS', 'Computer Science'),
        ('IT', 'Information Technology'),
        ('ECE', 'Electronics and Communication'),
        ('ME', 'Mechanical Engineering'),
        ('CE', 'Civil Engineering'),
        ('AIML', 'Artificial Intelligence & ML'),
    ]
    
    name = models.CharField(max_length=100)
    email = models.EmailField()
    department = models.CharField(max_length=4, choices=DEPARTMENT_CHOICES)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.name