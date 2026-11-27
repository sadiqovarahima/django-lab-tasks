import os
import sys
from pathlib import Path
import django

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "db_queries_lab.settings")
django.setup()

from django.db import connection, transaction


def run_raw_sql_demo():
    with connection.cursor() as cursor:
        # 1. Cədvəl yaradılması
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS student_accounts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                balance INTEGER NOT NULL
            )
        """)

        # Hər işə salmada təmiz test məlumatı əlavə edilir
        cursor.execute("DELETE FROM student_accounts")
        cursor.execute(
            "INSERT INTO student_accounts (full_name, balance) VALUES (%s, %s)",
            ["Rahime Sadiqova", 200],
        )

        # 2. Məlumatın oxunması
        cursor.execute("SELECT id, full_name, balance FROM student_accounts")
        rows = cursor.fetchall()
        print("Başlanğıc vəziyyət:", rows)

    # 3. Tranzaksiya nəzarəti və xəta zamanı rollback nümunəsi
    try:
        with transaction.atomic():
            with connection.cursor() as cursor:
                cursor.execute(
                    "UPDATE student_accounts SET balance = balance - %s WHERE full_name = %s",
                    [50, "Rahime Sadiqova"],
                )
            raise RuntimeError("Ödəniş təsdiqi zamanı xəta baş verdi!")
    except RuntimeError as exc:
        print("Tranzaksiya geri qaytarıldı (rollback):", exc)

    with connection.cursor() as cursor:
        cursor.execute("SELECT id, full_name, balance FROM student_accounts")
        after_rollback = cursor.fetchall()
        print("Rollback-dən sonrakı balans:", after_rollback)

    # 4. Bağlantının bağlanması və statusunun yoxlanılması
    print("Bağlanmadan əvvəl bağlantı açıqdır?:", connection.connection is not None)
    connection.close()
    print("connection.close() çağırıldıqdan sonra bağlantı açıqdır?:", connection.connection is not None)


if __name__ == "__main__":
    run_raw_sql_demo()