from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(
        name="Student",
        fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("student_id", models.CharField(max_length=16, unique=True, verbose_name="Student ID")),
            ("full_name", models.CharField(max_length=120, verbose_name="Full name")),
            ("email", models.EmailField(max_length=254, unique=True)),
            ("department", models.CharField(max_length=100)),
            ("year", models.PositiveSmallIntegerField(choices=[(1, "First year"), (2, "Second year"), (3, "Third year"), (4, "Fourth year")])),
            ("created_at", models.DateTimeField(auto_now_add=True)),
        ],
        options={"ordering": ["full_name"]},
    )]
