# Experiment 4 — Semester Timetable

**Reference number:** 26002443

A standalone Django website that displays a semester timetable as a weekly table. It includes weekday columns, course codes, rooms, morning and lunch breaks, responsive styling, and a print-friendly view.

The linked reference repositories provide the table-based Django exercise workflow, but do not include a real class schedule. The timetable currently uses clearly labeled sample subjects, times, and rooms. Replace the schedule entries in [`timetable/views.py`](timetable/views.py) with your official timetable.

## Run the program

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py runserver
```

Open <http://127.0.0.1:8000/>.

## Program files

- Django project settings and route: [`semester_site/`](semester_site/)
- Timetable view and sample schedule: [`timetable/views.py`](timetable/views.py)
- HTML page: [`timetable/templates/timetable/semester_timetable.html`](timetable/templates/timetable/semester_timetable.html)
- Responsive and print styling: [`timetable/static/timetable/timetable.css`](timetable/static/timetable/timetable.css)

## Reference repositories

- [berlin449/time_table](https://github.com/berlin449/time_table)
- [dr-pvijayan/slot_timetable](https://github.com/dr-pvijayan/slot_timetable)
- [selvasachein/slot](https://github.com/selvasachein/slot)

**GitHub repository:** https://github.com/chitritaganeshkumar/experiment4-26002443
