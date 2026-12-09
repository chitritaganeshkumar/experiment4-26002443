from django.urls import include, path

urlpatterns = [
    path("timetable/", include("timetable.urls")),
    path("", include("timetable.urls")),
]
