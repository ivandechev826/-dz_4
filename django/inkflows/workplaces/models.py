from django.db import models
from employees.models import Employee

class Workplace(models.Model):
    employee = models.OneToOneField(
        Employee,
        on_delete=models.CASCADE,
        related_name='workplace',)

    desk_number = models.CharField(max_length=20)

    extra_info = models.TextField(blank=True)

    def __str__(self):
        return f'Стол {self.desk_number} — {self.employee}'

