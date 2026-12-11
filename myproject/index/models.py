from django.db import models

class Worker(models.Model):
    name = models.CharField(max_length=25, blank=False)
    surname = models.CharField(max_length=50, blank=False)
    salary = models.IntegerField(default=0)

    def __str__(self) -> str:
        return f'{self.surname} {self.name}'
    
from datetime import date
from django.db import models

class Client(models.Model):
  surname = models.CharField(max_length=35, verbose_name="Фамилия")
  name = models.CharField(max_length=20, verbose_name="Имя")
  patronymic = models.CharField(max_length=35, verbose_name="Отчество")
  birth_date = models.DateField(verbose_name="Дата рождения")

  def __str__(self):
    return f"{self.surname} {self.name} {self.patronymic}"

  def is_adult(self):
    today = date.today()
    age = (
        today.year
        - self.birth_date.year
        - ((today.month, today.day) < (self.birth_date.month, self.birth_date.day))
    )
    return age >= 18
