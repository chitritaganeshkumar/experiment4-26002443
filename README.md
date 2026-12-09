# chitrita.g — Django ORM Exercise

**Reference number:** 26002443

A course registration web app built with Django and SQLite. It demonstrates a `CourseRegistration` ORM model, a primary key, six data fields, and ten sample records.

## Reference repository

This project follows the Django ORM setup workflow described in [selvasachein/ORM](https://github.com/selvasachein/ORM): create the Django app and model, make and apply migrations, register the model in Django admin, then add records. That repository provides an exercise README rather than application source code. The model here uses the course-registration database required by this assignment.

## Model fields

Each registration has an automatically generated primary key plus student name, student email, course name, semester, registration date, and enrollment status.

## Run locally

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata registrations
python manage.py runserver
```

Open <http://127.0.0.1:8000/>. The home page lists the sample records; use **Add registration** to create one. Each record can be viewed, edited, or deleted. The `/admin/` area is also available after creating a superuser with `python manage.py createsuperuser`.

This follows the reference workflow: install Django, create/apply migrations, create a superuser, and manage records through the app or Django admin.

To start with an empty database, skip `python manage.py loaddata registrations`. The fixture uses stable example data and can be loaded into a fresh database after migrations.

## Assignment checklist

- Meaningful table/model name: `CourseRegistration` (database table: `registrations_courseregistration`)
- Primary key: Django-generated `id` (`BigAutoField`)
- Fields: six registration fields, in addition to the primary key
- Sample data: ten records in `registrations/fixtures/registrations.json`
- ORM operations: list/search, create, detail, update, and delete

**GitHub repository:** [https://github.com/chitritaganeshkumar/experiment2-26002443](https://github.com/chitritaganeshkumar/experiment2-26002443)

## PROGRAM

The Django model, including its automatically generated primary key and six registration fields, is in [`registrations/models.py`](registrations/models.py):

```python
class CourseRegistration(models.Model):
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
```

Django adds the `id` primary key automatically. The model is registered in [`registrations/admin.py`](registrations/admin.py); ORM list/search and create, detail, update, and delete views are in [`registrations/views.py`](registrations/views.py). The full project is in this repository.

Run the program and load the ten example records:

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata registrations
python manage.py runserver
```

Open <http://127.0.0.1:8000/> to see the registrations, search by student or course, and manage records.

## OUTPUT

After loading the fixture, the home page shows these ten course registrations:

| ID | Student | Course | Semester | Status |
| ---: | --- | --- | --- | --- |
| 1 | Aarav Mehta | Introduction to Python | Fall 2026 | Enrolled |
| 2 | Ananya Iyer | Database Systems | Fall 2026 | Enrolled |
| 3 | Dev Patel | Web Development | Fall 2026 | Waitlisted |
| 4 | Diya Nair | Data Structures | Fall 2026 | Enrolled |
| 5 | Ishaan Rao | Computer Networks | Fall 2026 | Enrolled |
| 6 | Kavya Shah | Introduction to Python | Fall 2026 | Completed |
| 7 | Mira Das | Human-Computer Interaction | Spring 2027 | Enrolled |
| 8 | Neel Kumar | Database Systems | Spring 2027 | Enrolled |
| 9 | Sara Thomas | Web Development | Spring 2027 | Waitlisted |
| 10 | Vihaan Sen | Data Structures | Spring 2027 | Enrolled |

The registration list supports search; each result opens a detail page with edit and delete actions. A new registration can be added from the **Add registration** button.

