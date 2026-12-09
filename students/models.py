from django.db import models


class Student(models.Model):
    """A student record managed by the CRUD exercise."""

    student_id = models.CharField(max_length=16, unique=True, verbose_name="Student ID")
    full_name = models.CharField(max_length=120, verbose_name="Full name")
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100)
    year = models.PositiveSmallIntegerField(choices=[(1, "First year"), (2, "Second year"), (3, "Third year"), (4, "Fourth year")])
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["full_name"]

    def __str__(self):
        return f"{self.student_id} — {self.full_name}"
