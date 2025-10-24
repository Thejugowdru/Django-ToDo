from django.shortcuts import render, redirect, get_object_or_404
from .forms import AddTaskForm, UpdateTaskForm
from .models import Task
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic.base import View
from django.urls import reverse_lazy

# Create your views here.


class HomeView(LoginRequiredMixin, CreateView):
    model = Task
    form_class = AddTaskForm
    template_name = "core/index.html"
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tasks'] = Task.objects.filter(user=self.request.user)
        return context


class TaskCompleteView(View):
    def get(self, request, pk, *args, **kwargs):
        task = get_object_or_404(Task, pk=pk, user=request.user)
        task.complete = not task.complete
        task.save()
        return redirect('home')


class TaskUpdateView(UpdateView):
    model = Task
    template_name = "core/update.html"
    form_class = UpdateTaskForm
    success_url = reverse_lazy('home')


class TaskDeleteView(DeleteView):
    model = Task
    context_object_name = "task"
    success_url = reverse_lazy('home')
