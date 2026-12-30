from django.db import models
from django.conf import settings


class Course(models.Model):
    title = models.CharField(
        max_length=100,
        unique=True,
        verbose_name='Название курса'
    )
    preview = models.ImageField(
        upload_to='lms/previews_courses/',
        blank=True,
        null=True,
        verbose_name='Изображение',
    )
    description = models.TextField(verbose_name='Описание курса')
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        verbose_name='Владелец'
    )

    class Meta:
        verbose_name = 'Курс'
        verbose_name_plural = 'Курсы'

    def __str__(self):
        return self.title


class Lesson(models.Model):
    title = models.CharField(
        max_length=100,
        unique=True,
        verbose_name='Название урока'
    )
    description = models.TextField(verbose_name='Описание урока')
    preview = models.ImageField(
        upload_to='lms/previews_lessons/',
        blank=True,
        null=True,
        verbose_name='Изображение',
    )
    video_url = models.URLField(
        blank=True,
        null=True,
        verbose_name='Ссылка на видео'
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='lessons',
        verbose_name='Курс'
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        verbose_name='Владелец'
    )

    class Meta:
        verbose_name = 'Урок'
        verbose_name_plural = 'Уроки'

    def __str__(self):
        return self.title
