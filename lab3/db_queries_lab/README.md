# Laboratoriya №3: Django-da sorğuların idarəedilməsi

## İşin izahı
İlkin miqrasiyalar icra edilmiş, `django.db.connection` vasitəsilə birbaşa SQL sorğuları (cədvəl yaratma, əlavəetmə, oxuma) yazılmış, `transaction.atomic()` ilə xəta halında rollback nümayiş etdirilmiş və `connection.close()` ilə verilənlər bazası əlaqəsinin bağlanması və statusu yoxlanılmışdır.

## İşə salma təlimatı
python -m venv venv
source venv/Scripts/activate
python manage.py migrate
python sql_lab/db_demo.py