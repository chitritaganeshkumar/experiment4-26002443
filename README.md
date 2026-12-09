# chitrita.g — Django ORM and CRUD Exercises

**Reference number:** 26002443

A course registration web app built with Django and SQLite. It demonstrates a `CourseRegistration` ORM model, a primary key, six data fields, and ten sample records.

This repository now also includes **Ex 03**, a student directory with Django-based Create, Read, Update, and Delete (CRUD) operations, following the workflow in the [Berlin449/CURD reference repository](https://github.com/berlin449/CURD).

It includes **Ex 04**, a responsive semester timetable page inspired by the slot-based examples in [Berlin449/time_table](https://github.com/berlin449/time_table), [dr-pvijayan/slot_timetable](https://github.com/dr-pvijayan/slot_timetable), and [selvasachein/slot](https://github.com/selvasachein/slot). The displayed schedule is sample content pending the official course timetable.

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

## Ex 02 assignment checklist

- Meaningful table/model name: `CourseRegistration` (database table: `registrations_courseregistration`)
- Primary key: Django-generated `id` (`BigAutoField`)
- Fields: six registration fields, in addition to the primary key
- Sample data: ten records in `registrations/fixtures/registrations.json`
- ORM operations: list/search, create, detail, update, and delete

**GitHub repository:** [https://github.com/chitritaganeshkumar/experiment3-26002443](https://github.com/chitritaganeshkumar/experiment3-26002443)

## Ex 04 — Semester timetable website

Open <http://127.0.0.1:8000/timetable/> to view the weekly semester schedule. The responsive page groups lecture and practical sessions by weekday and time, marks morning and lunch breaks, and includes a print-friendly layout. Its sample courses and rooms are in [`timetable/views.py`](timetable/views.py); replace them with the official schedule when available.

The timetable page is implemented with a Django view and template in [`timetable/views.py`](timetable/views.py) and [`timetable/templates/timetable/semester_timetable.html`](timetable/templates/timetable/semester_timetable.html), with styling in [`timetable/static/timetable/timetable.css`](timetable/static/timetable/timetable.css).

## Ex 03 — Student CRUD web application

The student directory is available at <http://127.0.0.1:8000/students/>. It uses Django ORM and SQLite to add, view, edit, delete, and search student records.

### Student model

[`students/models.py`](students/models.py) defines a `Student` model with an automatic primary key and these fields: student ID, full name, email, department, year of study, and creation date. Student ID and email are unique.

### CRUD routes

| Operation | Page |
| --- | --- |
| Read and search | `/students/` |
| Create | `/students/new/` |
| Read one | `/students/<id>/` |
| Update | `/students/<id>/edit/` |
| Delete | `/students/<id>/delete/` |

The model is registered in Django admin, and the sample data contains ten students. The names, emails, and IDs in the fixture are example data.

### Run Ex 03

After installing requirements, run:

```bash
python manage.py migrate
python manage.py loaddata students
python manage.py runserver
```

The root page continues to show the Ex 02 course registrations. Open `/students/` for Ex 03.

### PROGRAM

The student model and CRUD operations are in [`students/models.py`](students/models.py), [`students/forms.py`](students/forms.py), and [`students/views.py`](students/views.py). Django URL routing is in [`students/urls.py`](students/urls.py). The model uses a Django-generated primary key and includes six student fields.

### OUTPUT

The screenshots below show the student list and the add, edit, and delete-confirmation pages.

![Student directory with sample records](outputs/students-list.jpg)

![Add student form](outputs/students-add.jpg)

![Edit student form](outputs/students-edit.jpg)

![Delete student confirmation](outputs/students-delete.jpg)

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
