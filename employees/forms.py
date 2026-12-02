from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model

from .models import Employee


User = get_user_model()


class EmployeeUserForm(UserCreationForm):

    class Meta:
        model = User

        fields = [
            "first_name",
            "last_name",
            "username",
            "email",
            "password1",
            "password2",
        ]

    def save(self, commit=True):
        user = super().save(commit=False)

        user.role = User.Role.EMPLOYEE

        if commit:
            user.save()

        return user

class EmployeeForm(forms.ModelForm):

    class Meta:
        model = Employee

        fields = [
            "employee_id",
            "department",
            "designation",
            "phone_number",
            "joining_date",
            "employment_status",
        ]

        widgets = {
            "joining_date": forms.DateInput(
                attrs={"type": "date"}
            ),
        }