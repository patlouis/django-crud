from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .models import Employee

def home(request):
    employees = Employee.objects.all()
    return render(request, "home.html", {'employees': employees})

def create_view(request):
    return render(request, "create.html")

def create_employee(request):
    if request.method == "POST":
        employee_id = request.POST.get("employee_id")
        employee_name = request.POST.get("employee_name")
        employee_dept = request.POST.get("employee_dept")

        if employee_id and employee_name and employee_dept:
            Employee.objects.create(
                employee_id=employee_id,
                employee_name=employee_name,
                employee_dept=employee_dept
            )
        return redirect("/")
    return render(request, "create.html")

def update_view (request, id):
    employee = get_object_or_404(Employee, id=id)
    return render(request, "update.html", {'employee': employee})

def update_employee(request, id):
    employee = get_object_or_404(Employee, id=id)

    if request.method == "POST":
        employee.employee_id = request.POST.get("employee_id", employee.employee_id)
        employee.employee_name = request.POST.get("employee_name", employee.employee_name)
        employee.employee_dept = request.POST.get("employee_dept", employee.employee_dept)
        employee.save()
        return redirect("/")
    return render(request, "update.html", {'employee': employee})

@require_POST
def delete_employee(request, id):
    employee = get_object_or_404(Employee, id=id)
    employee.delete()
    return redirect("/")
