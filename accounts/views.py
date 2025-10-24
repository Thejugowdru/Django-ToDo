from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.views import LoginView
# from django.contrib.auth.forms import UserCreationForm
from .forms import UserRegisterForm
from django.urls import reverse_lazy
from django.views.generic.edit import FormView


# Create your views here.
class UserLoginView(LoginView):
    template_name = "accounts/login.html"
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy('home')


class UserRegisterView(FormView):
    def post(self, request):
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
        return render(request, "accounts/register.html", {"form": form})

    def get(self, request):
        form = UserRegisterForm()
        return render(request, "accounts/register.html", {"form": form})
