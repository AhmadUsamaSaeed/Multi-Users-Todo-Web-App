from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo, Task
from django.contrib import messages
from django.contrib.auth import logout as auth_logout


# ---------------- SIGNUP ----------------
def signup(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if Todo.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists!')
            return render(request, 'signup.html')

        Todo.objects.create(name=name, email=email, password=password)
        messages.success(request, 'Account created successfully! Please login.')
        return redirect('login')

    return render(request, 'signup.html')


# ---------------- LOGIN ----------------
def login(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = Todo.objects.get(email=email, password=password)
            request.session['user_id'] = user.id   # ✅ STORE USER
            messages.success(request, f'Welcome {user.name}!')
            return redirect('home')
        except Todo.DoesNotExist:
            messages.error(request, 'Invalid email or password!')

    return render(request, 'login.html')


# ---------------- HOME ----------------
def home(request):
    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('login')

    user = Todo.objects.get(id=user_id)

    if request.method == "POST":
        task_title = request.POST.get('task')
        Task.objects.create(title=task_title, user=user)  # ✅ FIX
        return redirect('home')

    tasks = Task.objects.filter(user=user)  # ✅ USER TASKS ONLY
    return render(request, 'home.html', {'tasks': tasks})


# ---------------- DELETE ----------------
def delete(request, id):
    user_id = request.session.get('user_id')
    task = get_object_or_404(Task, id=id, user_id=user_id)
    task.delete()
    return redirect('home')


# ---------------- UPDATE ----------------
def update(request, id):
    user_id = request.session.get('user_id')
    task = get_object_or_404(Task, id=id, user_id=user_id)

    if request.method == "POST":
        task.title = request.POST.get('task')
        task.save()
        return redirect('home')

    return render(request, 'update.html', {'task': task})


# ---------------- LOGOUT ----------------
def logout(request):
    request.session.flush()
    auth_logout(request)
    return redirect('login')
