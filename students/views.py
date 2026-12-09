from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import StudentForm
from .models import Student


def student_list(request):
    query = request.GET.get("q", "").strip()
    students = Student.objects.all()
    if query:
        students = students.filter(
            Q(student_id__icontains=query)
            | Q(full_name__icontains=query)
            | Q(email__icontains=query)
            | Q(department__icontains=query)
        )
    return render(request, "students/student_list.html", {"students": students, "query": query})


def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, "students/student_detail.html", {"student": student})


def student_create(request):
    form = StudentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        student = form.save()
        return redirect("student_detail", pk=student.pk)
    return render(request, "students/student_form.html", {"form": form, "title": "Add student", "eyebrow": "NEW RECORD"})


def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("student_detail", pk=student.pk)
    return render(request, "students/student_form.html", {"form": form, "title": "Edit student", "eyebrow": "UPDATE RECORD"})


def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        return redirect("student_list")
    return render(request, "students/student_confirm_delete.html", {"student": student})
