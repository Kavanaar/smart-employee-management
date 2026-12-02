from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db import transaction

from .models import Employee
from .forms import EmployeeUserForm, EmployeeForm
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q

@login_required
def employee_list(request):

    if request.user.role != "ADMIN":
        raise PermissionDenied(
            "You do not have permission to view employees."
        )

    search = request.GET.get("search", "")

    employees = Employee.objects.select_related(
        "user", "department"
    ).all()

    if search:
        employees = employees.filter(
            Q(employee_id__icontains=search) |
            Q(user__username__icontains=search) |
            Q(department__name__icontains=search) |
            Q(designation__icontains=search)
        )

    return render(
        request,
        "employees/employee_list.html",
        {"employees": employees, "search": search}
    )

@login_required
def employee_create(request):

    if request.user.role != "ADMIN":
        raise PermissionDenied(
            "You do not have permission to create employees."
        )

    if request.method == "POST":

        user_form = EmployeeUserForm(request.POST)
        employee_form = EmployeeForm(request.POST)

        user_valid = user_form.is_valid()
        employee_valid = employee_form.is_valid()

        if user_valid and employee_valid:

            with transaction.atomic():

                user = user_form.save(commit=False)
                user.role = "EMPLOYEE"
                user.save()

                employee = employee_form.save(commit=False)
                employee.user = user
                employee.save()

            return redirect("employees:employee_list")

    else:

        user_form = EmployeeUserForm()
        employee_form = EmployeeForm()

    context = {
        "user_form": user_form,
        "employee_form": employee_form,
    }

    return render(
        request,
        "employees/employee_form.html",
        context
    )

@login_required
def employee_update(request, pk):

    if request.user.role != "ADMIN":
        raise PermissionDenied(
            "You do not have permission to update employees."
        )

    employee = get_object_or_404(Employee, pk=pk)

    if request.method == "POST":

        form = EmployeeForm(request.POST, instance=employee)

        if form.is_valid():
            form.save()
            return redirect("employees:employee_list")

    else:

        form = EmployeeForm(instance=employee)

    return render(
        request,
        "employees/employee_update.html",
        {"form": form, "employee": employee}
    )

@login_required
def employee_delete(request, pk):

    if request.user.role != "ADMIN":
        raise PermissionDenied(
            "You do not have permission to delete employees."
        )

    employee = get_object_or_404(Employee, pk=pk)

    if request.method == "POST":
        employee.delete()
        return redirect("employees:employee_list")

    return render(
        request,
        "employees/employee_delete.html",
        {"employee": employee}
    )