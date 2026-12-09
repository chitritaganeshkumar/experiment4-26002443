from django.shortcuts import render


def semester_timetable(request):
    """Show a sample weekly timetable; replace entries with the official schedule."""
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    slots = [
        {
            "time": "08:30 – 09:20",
            "sessions": [
                {"code": "CS401", "title": "Database Systems", "room": "B-204", "kind": "lecture"},
                {"code": "CS403", "title": "Computer Networks", "room": "A-301", "kind": "lecture"},
                {"code": "CS405", "title": "Web Technologies", "room": "B-202", "kind": "lecture"},
                {"code": "CS407", "title": "Software Engineering", "room": "C-105", "kind": "lecture"},
                {"code": "CS409", "title": "Artificial Intelligence", "room": "A-204", "kind": "lecture"},
            ],
        },
        {
            "time": "09:20 – 10:10",
            "sessions": [
                {"code": "CS403", "title": "Computer Networks", "room": "A-301", "kind": "lecture"},
                {"code": "CS401", "title": "Database Systems", "room": "B-204", "kind": "lecture"},
                {"code": "CS407", "title": "Software Engineering", "room": "C-105", "kind": "lecture"},
                {"code": "CS409", "title": "Artificial Intelligence", "room": "A-204", "kind": "lecture"},
                {"code": "CS405", "title": "Web Technologies", "room": "B-202", "kind": "lecture"},
            ],
        },
        {
            "time": "10:30 – 11:20",
            "sessions": [
                {"code": "CS405", "title": "Web Technologies", "room": "B-202", "kind": "lecture"},
                {"code": "CS407", "title": "Software Engineering", "room": "C-105", "kind": "lecture"},
                {"code": "CS409", "title": "Artificial Intelligence", "room": "A-204", "kind": "lecture"},
                {"code": "CS401", "title": "Database Systems", "room": "B-204", "kind": "lecture"},
                {"code": "CS403", "title": "Computer Networks", "room": "A-301", "kind": "lecture"},
            ],
        },
        {
            "time": "11:20 – 12:10",
            "sessions": [
                {"code": "CS407", "title": "Software Engineering", "room": "C-105", "kind": "lecture"},
                {"code": "CS409", "title": "Artificial Intelligence", "room": "A-204", "kind": "lecture"},
                {"code": "CS401", "title": "Database Systems", "room": "B-204", "kind": "lecture"},
                {"code": "CS403", "title": "Computer Networks", "room": "A-301", "kind": "lecture"},
                {"code": "CS405", "title": "Web Technologies", "room": "B-202", "kind": "lecture"},
            ],
        },
        {
            "time": "13:10 – 14:00",
            "sessions": [
                {"code": "DBL411", "title": "Database Lab", "room": "Lab 2", "kind": "lab"},
                {"code": "NET413", "title": "Networks Lab", "room": "Lab 4", "kind": "lab"},
                {"code": "WEL415", "title": "Web Technology Lab", "room": "Lab 1", "kind": "lab"},
                {"code": "AIL417", "title": "AI Lab", "room": "Lab 3", "kind": "lab"},
                None,
            ],
        },
        {
            "time": "14:00 – 14:50",
            "sessions": [
                {"code": "DBL411", "title": "Database Lab", "room": "Lab 2", "kind": "lab"},
                {"code": "NET413", "title": "Networks Lab", "room": "Lab 4", "kind": "lab"},
                {"code": "WEL415", "title": "Web Technology Lab", "room": "Lab 1", "kind": "lab"},
                {"code": "AIL417", "title": "AI Lab", "room": "Lab 3", "kind": "lab"},
                None,
            ],
        },
    ]
    return render(
        request,
        "timetable/semester_timetable.html",
        {"days": days, "slots": slots, "course_count": 9},
    )
