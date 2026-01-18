from django.shortcuts import render
from django.http import HttpResponse
from todo.models import Todo


def home(request):
    todo_task = Todo.objects.filter(is_complete=True)
    todo_pending = Todo.objects.filter(is_complete=False).order_by('-updated_at')
    return render(request, 'index.html', {'todo_task': todo_task, 'todo_pending': todo_pending})
