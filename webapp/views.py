
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login
from django.contrib import messages

# Create your views here.
def home(request):
    return render(request, 'Myapp/mainpage.html')







# SIGNUP VIEW
def signup(request):

    if request.method == "POST":

        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        mobile = request.POST.get('mobile')
        city = request.POST.get('city')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect('signup')

        if User.objects.filter(username=email).exists():
            messages.error(request, "Email already registered!")
            return redirect('signup')

        User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=fullname
        )

        messages.success(request, "Registration successful!")
        return redirect('login')

    return render(request, 'Myapp/signup.html')


# LOGIN VIEW
def login(request):

    if request.method == "POST":

        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:
            auth_login(request, user)
            return redirect('home')

        else:
            messages.error(request, "Invalid email or password!")

    return render(request, 'Myapp/Login.html')
