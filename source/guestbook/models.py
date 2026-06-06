from django.db import models

class Guestbook(models.Model):
    STATUS_CHOICES = [
        ('active', 'Активно'),
        ('blocked', 'Заблокировано'),
    ]
    autor_name = models.CharField(max_length=200, null=False, blank=False, verbose_name="имя автора")
    autor_email = models.EmailField(null=False, blank=False, verbose_name="электронная почта")
    text = models.TextField(null=False, blank=False, verbose_name="текст записи")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="время создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="время редактирования")
    status = models.CharField(max_length=25, choices=STATUS_CHOICES, default='active', verbose_name="Статус")

    def __str__(self):
        return self.autor_name[:50]

    class Meta:
        db_table = "Guestbook"
        verbose_name = "гостевая книга"