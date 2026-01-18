from django.contrib import admin
from .models import Todo

# Register your models here.


class TaskAdmin(admin.ModelAdmin):
    list_display = ('todo', 'is_complete', 'updated_at')
    search_fields = ('todo',)

admin.site.register(Todo, TaskAdmin)
