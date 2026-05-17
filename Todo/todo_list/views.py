from django.shortcuts import render
from django.http import JsonResponse
from todo.models import Todo


def home(request):
    # all_task = Todo.objects.all().values(
    #     'id' , 'todo' , 'updated_at' , 'is_complete'
    # ) 
    todo_task = Todo.objects.filter(is_complete=True)
    todo_pending = Todo.objects.filter(is_complete=False).order_by('-updated_at')
    return render(request, 'index.html', {'todo_task': todo_task, 'todo_pending': todo_pending})
    # return JsonResponse(
    #     list(all_task),
    #     safe=False
    # )
