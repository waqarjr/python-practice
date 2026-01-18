from django.shortcuts import render
from django.http import HttpResponse
from employees.models import Employees


def home(request):
    employees = Employees.objects.all()
    context = {
        'employees' : employees
    }
    return render(request, 'index.html',context)
