from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=100, verbose_name='укажите название книги')
    description = models.TextField(verbose_name='укажите описание книги')
    image = models.ImageField(upload_to='book/',  null=True, verbose_name='загрузите фото')
    author = models.CharField(max_length=100, verbose_name='укажите автора')
    created_at = models.DateField(auto_now_add=True)
    views = models.PositiveIntegerField(default=0, null=True)

def _str_(self):
    return f"{self.title} - {self.created_at}"

class Meta:
    verbose_name = 'книга'
    verbose_name_plural = 'книги'



