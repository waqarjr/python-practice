from django.shortcuts import redirect, get_object_or_404, render
from todo.models import Todo
from django.http import HttpResponse, Http404
# Create your views here.


def addTask(request):
    task = request.POST['task']
    Todo.objects.create(todo=task)
    return redirect('home')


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
