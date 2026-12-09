from django.urls import path
from . import views

urlpatterns = [
    path("", views.registration_list, name="registration_list"),
    path("registrations/new/", views.registration_create, name="registration_create"),
    path("registrations/<int:pk>/", views.registration_detail, name="registration_detail"),
    path("registrations/<int:pk>/edit/", views.registration_update, name="registration_update"),
    path("registrations/<int:pk>/delete/", views.registration_delete, name="registration_delete"),
]
