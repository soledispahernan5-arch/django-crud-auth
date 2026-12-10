from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.utils import timezone

from .models import Task
from .forms import TaskForm


def home(request):
    return render(request, 'home.html')


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('tasks')
    else:
        form = UserCreationForm()

    return render(request, 'signup.html', {'form': form})


def signin(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)

        if form.is_valid():
            login(request, form.get_user())
            return redirect('tasks')
    else:
        form = AuthenticationForm()

    return render(request, 'signin.html', {'form': form})


@login_required
def signout(request):
    logout(request)
    return redirect('home')


@login_required
def tasks(request):
    task_list = Task.objects.filter(
        user=request.user,
        datecompleted__isnull=True
    )

    return render(request, 'tasks.html', {'tasks': task_list})


@login_required
def create_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            new_task = form.save(commit=False)
            new_task.user = request.user
            new_task.save()
            return redirect('tasks')
    else:
        form = TaskForm()

    return render(request, 'create_task.html', {'form': form})

@login_required
def task_detail(request, task_id):
    task = get_object_or_404(
        Task,
        pk=task_id,
        user=request.user
    )

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect('tasks')
    else:
        form = TaskForm(instance=task)

    return render(request, 'task_detail.html', {
        'task': task,
        'form': form
    })


@login_required
def complete_task(request, task_id):
    task = get_object_or_404(
        Task,
        pk=task_id,
        user=request.user
    )

    if request.method == 'POST':
        task.datecompleted = timezone.now()
        task.save()
        return redirect('tasks')

    return redirect('task_detail', task_id=task.id)


@login_required
def delete_task(request, task_id):
    task = get_object_or_404(
        Task,
        pk=task_id,
        user=request.user
    )

    if request.method == 'POST':
        task.delete()
        return redirect('tasks')

    return redirect('task_detail', task_id=task.id)

@login_required
def completed_tasks(request):
    task_list = Task.objects.filter(
        user=request.user,
        datecompleted__isnull=False
    )

    return render(request, 'completed_tasks.html', {
        'tasks': task_list
    })