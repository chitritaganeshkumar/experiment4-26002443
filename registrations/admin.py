from django.contrib import admin
from .models import CourseRegistration


@admin.register(CourseRegistration)
class CourseRegistrationAdmin(admin.ModelAdmin):
    list_display = ("student_name", "course_name", "semester", "status", "registration_date")
    list_filter = ("semester", "status")
    search_fields = ("student_name", "student_email", "course_name")
