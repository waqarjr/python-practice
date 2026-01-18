from django.urls import path, include
from .views import addTask, mark_as_done, delete_as_task, edit_as_task, pending_as_task, editable_as_task

urlpatterns = [
    path('addTask/', addTask, name="add_task"),
    path('mark_done/<int:id>', mark_as_done, name="mark_as_done"),
    path('delete_task/<int:id>', delete_as_task, name="delete_as_task"),
    path('edit_task/<int:id>', edit_as_task, name="edit_as_task"),
    path('pending_task/<int:id>', pending_as_task, name="pending_as_task"),
    path('editable_task/<int:id>', editable_as_task, name="editable_as_task")
]
