from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.title


class Settings(models.Model):
    title = models.CharField(
        max_length=255,
        verbose_name='Название сайта'
    )
    description = models.TextField(
        verbose_name='Описание сайта'
    )
    logo = models.ImageField(
        upload_to='settings/',
        verbose_name='Логотип сайта'
    )
    icon = models.ImageField(
        upload_to='settings/',
        verbose_name='Иконка сайта'
    )
    email = models.EmailField(
        verbose_name='Контактный email'
    )
    phone = models.CharField(
        max_length=50,
        verbose_name='Номер телефона'
    )
    locate = models.CharField(
        max_length=255,
        verbose_name='Адрес'
    )

    class Meta:
        verbose_name = 'Настройка сайта'
        verbose_name_plural = 'Настройки сайта'

    def __str__(self):
        return self.title
