from django.db import models


class Faculty(models.Model):
    name = models.CharField(max_length=120, unique=True)
    city = models.CharField(max_length=80, default="Bakı")

    def __str__(self):
        return self.name


class Subject(models.Model):
    faculty = models.ForeignKey(
        Faculty,
        on_delete=models.CASCADE,
        related_name="subjects",
    )
    title = models.CharField(max_length=150)
    credits = models.IntegerField(default=3)
    student_count = models.IntegerField(default=0)

    def __str__(self):
        return self.title