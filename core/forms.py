from django import forms
from .models import Task


class AddTaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["task"]

        widgets = {
            'task': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Add new task'}),
        }


class UpdateTaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["task", "complete"]

        widgets = {
            "task": forms.TextInput(attrs={"class": "task-text"}),
            "complete": forms.CheckboxInput(attrs={"class": "task-complete"}),
        }
