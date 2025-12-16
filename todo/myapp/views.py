from django.shortcuts import render, redirect, get_object_or_404

from .models import Todo, Task
from django.contrib import messages
from django.contrib.auth import logout as auth_logout

# Create your views here.

# This function handles the signup (registration) logic.
def signup(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if Todo.objects.filter(email=email).exists():
            return render(request, 'myapp/signup.html', {'error': 'Email already exists!'})

        user = Todo(name=name, email=email, password=password)
        user.save()
        messages.success(request, 'Account created successfully! Please login.')
        return redirect('login')
    
    return render(request, 'signup.html')


# This function handles the login (registration) logic.
def login(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = Todo.objects.get(email=email, password=password)
            messages.success(request, f'Welcome {user.name}!')
            return redirect('home')
        except Todo.DoesNotExist:
            messages.error(request, 'Invalid email or password!')
            return render(request, 'login.html')

    return render(request, 'login.html')



# Home page view (after login)
def home(request):
     if request.method == "POST":
        task_title = request.POST.get('task')
        Task.objects.create(title=task_title)
        return redirect('home')
     tasks = Task.objects.all()
     return render(request, 'home.html', {'tasks': tasks})



def delete(request, id):
    task = get_object_or_404(Task, id=id)
    task.delete()
    return redirect('home')



def logout(request):
    auth_logout(request)
    return redirect('login')



def update(request, id):
    task = get_object_or_404(Task, id=id)

    if request.method == "POST":
        task.title = request.POST.get('task')
        task.save()
        return redirect('home')

    return render(request, 'update.html', {'task': task})

