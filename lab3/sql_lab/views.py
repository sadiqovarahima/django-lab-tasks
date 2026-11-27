from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from django.db import connection, transaction


def sql_demo_view(request):
    with connection.cursor() as cursor:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS lab3_courses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                credits INTEGER NOT NULL
            )
        """)
        cursor.execute(
            "INSERT INTO lab3_courses (title, credits) VALUES (%s, %s)",
            ["Django və Veb Texnologiyaları", 5],
        )
        cursor.execute("SELECT id, title, credits FROM lab3_courses")
        courses = cursor.fetchall()

    try:
        with transaction.atomic():
            with connection.cursor() as cursor:
                cursor.execute(
                    "UPDATE lab3_courses SET credits = %s WHERE title = %s",
                    [10, "Django və Veb Texnologiyaları"],
                )
            raise ValueError("Simulyasiya edilmiş xəta — dəyişiklik geri qaytarılır")
    except ValueError:
        pass

    with connection.cursor() as cursor:
        cursor.execute("SELECT id, title, credits FROM lab3_courses")
        final_courses = cursor.fetchall()

    connection.close()
    is_closed = connection.connection is None

    html = (
        f"<h2>Lab 3: SQL, Tranzaksiya və Bağlantı</h2>"
        f"<p><b>Sorğudan sonrakı kurslar:</b> {courses}</p>"
        f"<p><b>Rollback-dən sonrakı vəziyyət:</b> {final_courses}</p>"
        f"<p><b>Bağlantı bağlandı (connection.connection is None):</b> {is_closed}</p>"
    )
    return HttpResponse(html)