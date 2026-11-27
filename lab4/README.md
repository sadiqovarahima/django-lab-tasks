# Laboratoriya №4: Django ORM Modelləri, Miqrasiyalar və Admin Panel

## İşin izahı
`Department` və `Course` modelləri yaradılmış, `ForeignKey` əlaqəsi qurulmuş, `makemigrations` və `migrate` ilə verilənlər bazası cədvəlləri formalaşdırılmış və modellər Django Admin panelində qeydiyyata alınmışdır.

## İşə salma təlimatı
python -m venv venv
source venv/Scripts/activate
python manage.py migrate
python manage.py runserver