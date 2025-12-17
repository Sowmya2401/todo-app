from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo
from django.contrib.auth import authenticate, login ,logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required



def index(request):
    return render(request, "index.html")

@login_required(login_url='login')
def todo(request):
    tasks = Todo.objects.filter(user=request.user)

    if request.method == "POST":
        task_name = request.POST.get("task")
        Todo.objects.create(user=request.user,todo_name=task_name)
        return redirect("todo")  # refresh page after insert

    context = {
        "tasks": tasks
    }
    return render(request, "todo.html", context)

@login_required(login_url='login')
def edit(request, id):
    task = get_object_or_404(Todo, id=id)

    if request.method == "POST":
        new_name = request.POST.get("task")
        task.todo_name = new_name
        task.save()
        return redirect("todo")

    return render(request, "edit.html", {"task": task})

@login_required(login_url='login')
def delete(request, id):
    task = get_object_or_404(Todo, id=id)
    task.delete()
    return redirect("todo")

@login_required(login_url='login')
def finish(request, id):
    task = get_object_or_404(Todo, id=id)
    task.status = True
    task.save()
    return redirect("todo")

def login_user(request):
    if request.method == "POST":
        username = request.POST.get("uname")
        password = request.POST.get("pass")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("todo")  # go to todo list
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")

def signup(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
            return redirect('signup')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()

        messages.success(request, "Account created successfully! Please login.")
        return redirect('login')

    return render(request, 'signup.html')

def user_logout(request):
    logout(request)
    messages.info(request,"You have been logged out successfuly")
    return redirect("login")
