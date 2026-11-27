from django.shortcuts import render


def home(request):
    context = {
        "student_name": "Rahimə Sadiqova",
        "program": "İnformasiya texnologiyaları",
    }
    return render(request, "portal/home.html", context)


def courses(request):
    course_list = [
        {"title": "Python və Django", "credits": 5},
        {"title": "Verilənlər bazaları", "credits": 4},
        {"title": "Kompüter şəbəkələri", "credits": 4},
    ]
    return render(request, "portal/courses.html", {"courses": course_list})