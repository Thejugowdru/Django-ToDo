from django.shortcuts import render, redirect, get_object_or_404
from .forms import AddTaskForm, UpdateTaskForm
from .models import Task
from django.contrib.auth.decorators import login_required

# Create your views here.


@login_required
def home(request):
    all_tasks = Task.objects.filter(user=request.user)
    if request.method == "POST":
        form = AddTaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('home')
        return render(request, "core/index.html", {"form": form, "tasks": all_tasks})

    form = AddTaskForm()
    return render(request, "core/index.html", {"form": form, "tasks": all_tasks})


def task_complete(request, pk):
    task = get_object_or_404(Task, id=pk)
    task.complete = not (task.complete)
    task.save()
    return redirect('home')


def task_update(request, pk):
    task = get_object_or_404(Task, id=pk)

    if request.method == "POST":
        form = UpdateTaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = UpdateTaskForm(instance=task)

    return render(request, "core/update.html", {
        "form": form,
        "tasks": Task.objects.all()
    })


def task_delete(request, pk):
    task = get_object_or_404(Task, id=pk)
    task.delete()
    return redirect('home')
