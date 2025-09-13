# new_app/views.py

from django.shortcuts import render, redirect
from django.contrib import messages, auth
from .forms import UserForm
from django.contrib.auth.forms import User

def User_form(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            username = request.POST.get('username')
            email = request.POST.get('email')
            password = request.POST.get('password')
            messages.success(request, "✅ Your form was submitted successfully!")
            form = UserForm()
    else:
        form = UserForm()


    return render(request, 'user_forms.html', {'form': form})


def register(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        if User.objects.filter(username=username).exists():
            messages.info(request,'thi username already exists')

        else:
            user=User.objects.create_user(username=username,password=password)
            user.save()
            return redirect('login')

    return render(request,'register.html')



def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = auth.authenticate(username=username, email=email, password=password)

        if user is not None:
            auth.login(request, user)
            return redirect('home')
    return render(request, 'login.html')

def logout(request):
     auth.logout(request)
     return redirect('login')



def home(request):
    return render(request,'home.html')




