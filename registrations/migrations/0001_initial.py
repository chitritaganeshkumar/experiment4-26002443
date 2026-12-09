from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(
        name="CourseRegistration",
        fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("student_name", models.CharField(max_length=120)),
            ("student_email", models.EmailField(max_length=254)),
            ("course_name", models.CharField(max_length=140)),
            ("semester", models.CharField(max_length=40)),
            ("registration_date", models.DateField()),
            ("status", models.CharField(choices=[("Enrolled", "Enrolled"), ("Waitlisted", "Waitlisted"), ("Completed", "Completed")], default="Enrolled", max_length=12)),
        ],
        options={"ordering": ["student_name", "course_name"]},
    )]
