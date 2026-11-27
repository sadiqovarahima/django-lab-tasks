from django.urls import path
from . import views

urlpatterns = [
    path('sql-demo/', views.sql_demo_view, name='sql_demo'),
]