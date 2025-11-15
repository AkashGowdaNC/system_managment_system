from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Student, Teacher, Course

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'department', 'course']
    list_filter = ['department', 'course']
    search_fields = ['name', 'email']

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'specialization']
    filter_horizontal = ['courses']
    search_fields = ['name', 'email']

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'description']
    search_fields = ['title']

admin.site.site_header = "EduSmart Campus Admin"
admin.site.site_title = "EduSmart Admin Portal"
admin.site.index_title = "Welcome to EduSmart Campus Administration"