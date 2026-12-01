from django.contrib import admin
from . import models

class BookAdmin(admin.ModelAdmin):
    exclude = ('views',)

admin.site.register(models.Book, BookAdmin)
