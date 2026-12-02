
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.views.decorators.http import require_POST
from django.core.exceptions import PermissionDenied
from .models import User
from .decorators import role_required

def login_page(request):

    if request.user.is_authenticated:
        return redirect('accounts:dashboard')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)

            return redirect('accounts:dashboard')

        else:
            return render(
                request,
                'accounts/login.html',
                {
                    'error': 'Invalid username or password.'
                }
            )

    return render(request, 'accounts/login.html')


@login_required(login_url='accounts:login')
def dashboard(request):

    if request.user.role == User.Role.ADMIN:
        return redirect('accounts:admin_dashboard')

    elif request.user.role == User.Role.HR:
        return redirect('accounts:hr_dashboard')

    elif request.user.role == User.Role.EMPLOYEE:
        return redirect('accounts:employee_dashboard')

    raise PermissionDenied("Invalid user role.")


@login_required(login_url='accounts:login')
@require_POST
def logout_page(request):
    logout(request)
    return redirect('accounts:login')


@role_required(User.Role.ADMIN)
def admin_dashboard(request):
    return render(
        request,
        'accounts/dashboard.html',
        {'dashboard_title': 'Admin Dashboard'}
    )


@role_required(User.Role.HR)
def hr_dashboard(request):
    return render(
        request,
        'accounts/dashboard.html',
        {'dashboard_title': 'HR Dashboard'}
    )


@role_required(User.Role.EMPLOYEE)
def employee_dashboard(request):
    return render(
        request,
        'accounts/dashboard.html',
        {'dashboard_title': 'Employee Dashboard'}
    )
