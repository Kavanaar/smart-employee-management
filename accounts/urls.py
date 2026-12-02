
from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('login/', views.login_page, name='login'),

    path('logout/', views.logout_page, name='logout'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path(
        'dashboard/admin/',
        views.admin_dashboard,
        name='admin_dashboard'
    ),

    path(
        'dashboard/hr/',
        views.hr_dashboard,
        name='hr_dashboard'
    ),

    path(
        'dashboard/employee/',
        views.employee_dashboard,
        name='employee_dashboard'
    ),
]
