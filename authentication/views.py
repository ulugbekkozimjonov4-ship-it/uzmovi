from django.contrib.auth import authenticate, login as auth_login, logout
from django.shortcuts import redirect, render
from django.contrib import messages
from django.contrib.auth.models import User


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)
            return redirect('home')

        messages.error(request, "Foydalanuvchi nomi yoki parol noto'g'ri.")

    return render(request, 'login.html')


def register(request):
    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if not username or not email or not password or not confirm_password:
            messages.error(request, "Barcha maydonlarni to'ldiring.")
            return redirect('register')

        if password != confirm_password:
            messages.error(request, "Parollar mos kelmadi.")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Bu foydalanuvchi nomi band.")
            return redirect('register')

        if User.objects.filter(email__iexact=email).exists():
            messages.error(request, "Bu email bilan hisob allaqachon mavjud.")
            return redirect('register')

        user = User.objects.create_user(
            email=email,
            username=username,
            password=password,
        )

        auth_login(request, user)
        return redirect('home')

    return render(request, 'register.html')


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('splash')

    return redirect('home')
