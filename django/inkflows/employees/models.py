from django.db import models
from django.contrib.auth.models import User

class Employee(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE,verbose_name="Пользователь")
    GENDER_CHOICES = [
        ('M', 'Мужской'),
        ('F', 'Женский'),]
    gender = models.CharField(max_length=1,choices=GENDER_CHOICES,default='M',verbose_name="Пол")
    patronymic = models.CharField(max_length=150,blank=True,verbose_name="Отчество")
    skills = models.CharField(max_length=300,blank=True,help_text='Навыки через запятую',verbose_name="Навыки")
    skill_level = models.PositiveSmallIntegerField(default=1,help_text='От 1 до 10',verbose_name="Уровень навыков")
    description = models.TextField(blank=True,verbose_name="Описание")

    class Meta:
        verbose_name = "Сотрудник"
        verbose_name_plural = "Сотрудники"

    def __str__(self):
        if self.user.first_name and self.user.last_name:
            return f'{self.user.first_name} {self.user.last_name}'
        return self.user.username


class EmployeeImage(models.Model):
    employee = models.ForeignKey(Employee,on_delete=models.CASCADE,related_name='images',verbose_name="Сотрудник")
    image = models.ImageField(upload_to='employee_images/',verbose_name="Изображение")
    order = models.PositiveIntegerField(default=0,help_text="Порядковый номер",verbose_name="Порядок")

    class Meta:
        ordering = ['order']
        verbose_name = "Фото сотрудника"
        verbose_name_plural = "Фотографии сотрудников"

    def __str__(self):
        return f"Фото {self.order} для {self.employee}"

