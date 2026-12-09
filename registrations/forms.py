from django import forms
from .models import CourseRegistration


class CourseRegistrationForm(forms.ModelForm):
    class Meta:
        model = CourseRegistration
        fields = ["student_name", "student_email", "course_name", "semester", "registration_date", "status"]
        widgets = {"registration_date": forms.DateInput(attrs={"type": "date"})}
