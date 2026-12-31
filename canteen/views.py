
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages


def home(request):
    return render(request, 'canteen/home.html')


def menu(request):
    return render(request, 'canteen/menu.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('menu')
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'canteen/login.html')


def register_view(request):
    return render(request, 'canteen/register.html')
