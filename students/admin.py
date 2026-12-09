from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("student_id", "full_name", "email", "department", "year")
    list_filter = ("department", "year")
    search_fields = ("student_id", "full_name", "email")
