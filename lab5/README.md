# Laboratoriya №5: Django ORM Sorğuları və Optimizasiya

## İşin izahı
`Faculty` və `Subject` modelləri əsasında Django ORM ilə əsas CRUD əməliyyatları (`create`, `filter`, `exclude`, `order_by`, `update`, `delete`), aqreqasiya və annotasiya (`aggregate`, `annotate` ilə `Sum`, `Avg`, `Count`), həmçinin `select_related()` vasitəsilə əlaqəli sorğuların optimallaşdırılması icra edilmişdir.

## İşə salma təlimatı
python -m venv venv
source venv/Scripts/activate
python manage.py makemigrations
python manage.py migrate
python queries/orm_demo.py