from django.shortcuts import render
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, render
from employees.models import Employees
# Create your views here.


def employees_details(request, pk):
    employees = get_object_or_404(Employees, pk=pk)
    return render(request, 'employees.html', {'employees': employees})
    # try:
    #     employees = Employees.objects.get(pk=pk)
    #     print(employees)
    # except:
    #     return Http404
