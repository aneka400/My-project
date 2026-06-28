from django.db import models


class UserName(models.Model):
    name = models.CharField(max_length=150)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Имя пользователя'
        verbose_name_plural = 'Имена пользователей'
        ordering = ['-created_at']

    def __str__(self):
        return self.name
