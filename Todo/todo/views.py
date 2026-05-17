from django.shortcuts import redirect, get_object_or_404, render
from todo.models import Todo
from django.http import JsonResponse, Http404
# Create your views here.
import json
from django.views.decorators.csrf import csrf_exempt


def addTask(request):
    task = request.POST['task']
    Todo.objects.create(todo=task)
    return redirect('home')
# @csrf_exempt
# def addTask(request):
#     if request.method == "POST":
#         data = json.loads(request.body)
#         task = data.get("task")
#         if not task:
#             return JsonResponse(
#                 {"error": "task field is required"},
#                 status=400
#             )

#         todo = Todo.objects.create(todo=task)

#         return JsonResponse({
#             "id": todo.id,
#             "task": todo.todo,
#             "status": "Task created successfully"
#         }, status=201)

#     return JsonResponse({"error": "Only POST method allowed"}, status=405)


def mark_as_done(request, id):
    task = get_object_or_404(Todo, id=id)
    task.is_complete = True
    task.save()
    return redirect('home')


def delete_as_task(request, id):
    print(id)
    try:
        todo = Todo.objects.get(id=id)
        todo.delete()
        return redirect('home')
    except:
        return Http404


def edit_as_task(request, id):
    print(id)
    task = get_object_or_404(Todo, id=id)
    return render(request, 'edit.html', {"task": task})


def pending_as_task(request, id):
    task = get_object_or_404(Todo, id=id)
    task.is_complete = False
    task.save()
    return redirect('home')


def editable_as_task(request, id):
    update_task = request.POST['task']
    task = get_object_or_404(Todo, id=id)
    task.todo = update_task
    task.save()
    return redirect('home')
