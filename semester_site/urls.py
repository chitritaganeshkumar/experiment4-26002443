from django.urls import path

from timetable.views import semester_timetable

urlpatterns = [
    path("", semester_timetable, name="semester_timetable"),
]
