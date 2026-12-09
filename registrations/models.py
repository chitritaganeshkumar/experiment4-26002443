from django.db import models


class CourseRegistration(models.Model):
    """A student's enrollment in a course."""

    student_name = models.CharField(max_length=120)
    student_email = models.EmailField()
    course_name = models.CharField(max_length=140)
    semester = models.CharField(max_length=40)
    registration_date = models.DateField()
    status = models.CharField(
        max_length=12,
        choices=[("Enrolled", "Enrolled"), ("Waitlisted", "Waitlisted"), ("Completed", "Completed")],
        default="Enrolled",
    )

    class Meta:
        ordering = ["student_name", "course_name"]

    def __str__(self):
        return f"{self.student_name} — {self.course_name}"
