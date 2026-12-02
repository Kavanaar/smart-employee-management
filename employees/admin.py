from django.contrib import admin
from .models import Department, Employee


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "created_at",
        "updated_at",
    )

    search_fields = ("name", "description")

    ordering = ("name",)

    readonly_fields = ("created_at", "updated_at")


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):

    list_display = (
        "employee_id",
        "user",
        "department",
        "designation",
        "joining_date",
        "employment_status",
    )

    search_fields = (
        "employee_id",
        "user__username",
        "user__first_name",
        "user__last_name",
        "user__email",
        "designation",
    )

    list_filter = (
        "department",
        "employment_status",
        "joining_date",
    )

    ordering = ("employee_id",)

    readonly_fields = ("created_at", "updated_at")

    list_select_related = ("user", "department")

    list_per_page = 20