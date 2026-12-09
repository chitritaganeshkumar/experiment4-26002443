from django.shortcuts import get_object_or_404, redirect, render
from .forms import CourseRegistrationForm
from .models import CourseRegistration


def registration_list(request):
    registrations = CourseRegistration.objects.all()
    query = request.GET.get("q", "").strip()
    if query:
        registrations = registrations.filter(student_name__icontains=query) | registrations.filter(course_name__icontains=query)
    return render(request, "registrations/registration_list.html", {"registrations": registrations, "query": query})


def registration_detail(request, pk):
    registration = get_object_or_404(CourseRegistration, pk=pk)
    return render(request, "registrations/registration_detail.html", {"registration": registration})


def registration_create(request):
    form = CourseRegistrationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        registration = form.save()
        return redirect("registration_detail", pk=registration.pk)
    return render(request, "registrations/registration_form.html", {"form": form, "title": "New registration"})


def registration_update(request, pk):
    registration = get_object_or_404(CourseRegistration, pk=pk)
    form = CourseRegistrationForm(request.POST or None, instance=registration)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("registration_detail", pk=registration.pk)
    return render(request, "registrations/registration_form.html", {"form": form, "title": "Edit registration"})


def registration_delete(request, pk):
    registration = get_object_or_404(CourseRegistration, pk=pk)
    if request.method == "POST":
        registration.delete()
        return redirect("registration_list")
    return render(request, "registrations/registration_confirm_delete.html", {"registration": registration})
