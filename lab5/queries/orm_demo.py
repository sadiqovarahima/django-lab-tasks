import os
import sys
from pathlib import Path
import django

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "orm_lab.settings")
django.setup()

from django.db.models import Avg, Count, Sum
from queries.models import Faculty, Subject


def run_orm_demo():
    # Əvvəlki test məlumatlarını təmizləyib yenidən yaradırıq
    Subject.objects.all().delete()
    Faculty.objects.all().delete()

    # 1. Create
    it_faculty = Faculty.objects.create(name="İnformasiya texnologiyaları", city="Bakı")
    math_faculty = Faculty.objects.create(name="Tətbiqi riyaziyyat", city="Bakı")

    Subject.objects.create(faculty=it_faculty, title="Python və Django", credits=5, student_count=28)
    Subject.objects.create(faculty=it_faculty, title="Verilənlər bazası", credits=4, student_count=24)
    Subject.objects.create(faculty=math_faculty, title="Diskret riyaziyyat", credits=4, student_count=30)

    # 2. Read / Filter / Exclude / Order
    print("Bütün fənlər:", list(Subject.objects.values_list("title", "credits")))
    print("4 və ya daha çox krediti olanlar:", list(Subject.objects.filter(credits__gte=4).values_list("title", flat=True)))
    print("Python olmayan fənlər:", list(Subject.objects.exclude(title__icontains="Python").values_list("title", flat=True)))
    print("Tələbə sayına görə azalan sıra:", list(Subject.objects.order_by("-student_count").values_list("title", "student_count")))

    # 3. Update
    Subject.objects.filter(title="Verilənlər bazası").update(student_count=26)
    updated_db = Subject.objects.get(title="Verilənlər bazası")
    print("Yenilənmiş tələbə sayı (Verilənlər bazası):", updated_db.student_count)

    # 4. Aggregate & Annotate
    stats = Subject.objects.aggregate(
        total_students=Sum("student_count"),
        avg_credits=Avg("credits"),
    )
    print("Ümumi statistika:", stats)

    faculty_counts = Faculty.objects.annotate(subject_total=Count("subjects")).values_list("name", "subject_total")
    print("Fakültələr üzrə fənn sayı:", list(faculty_counts))

    # 5. select_related (N+1 probleminin qarşısının alınması)
    for subj in Subject.objects.select_related("faculty"):
        print(f"Fənn: {subj.title} | Fakültə: {subj.faculty.name}")

    # 6. Delete
    deleted_count, _ = Subject.objects.filter(title="Diskret riyaziyyat").delete()
    print("Silinən obyekt sayı:", deleted_count)


if __name__ == "__main__":
    run_orm_demo()