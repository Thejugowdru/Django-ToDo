from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
# from django.contrib.auth.forms import UserCreationForm
from .forms import UserRegisterForm


# Create your views here.
def user_login(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == "POST":
        uname = request.POST['uname']
        password = request.POST['password']
        user = authenticate(request, username=uname, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        return render(request, "accounts/login.html")

    return render(request, "accounts/login.html")


def user_logout(request):
    logout(request)
    return redirect('login')


def user_register(request):
    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
        return render(request, "accounts/register.html", {"form": form})

    form = UserRegisterForm()
    return render(request, "accounts/register.html", {"form": form})
