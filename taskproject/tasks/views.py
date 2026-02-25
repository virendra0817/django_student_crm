from django.shortcuts import render

from .models import  Task


# Create your views here.
from django.shortcuts import render, redirect
from .models import Task

def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'tasks/task_list.html', {'tasks': tasks})

def add_task(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        Task.objects.create(title=title)
        return redirect('task_list')
    return render(request, 'tasks/add_task.html')

def delete_task(request, id):
    task = Task.objects.get(id=id)
    task.delete()
    return redirect('task_list')
def update_task(request, id):
    task = Task.objects.get(id=id)

    if request.method == 'POST':
        task.title = request.POST.get('title')
        task.save()
        return redirect('task_list')

    return render(request, 'tasks/update_task.html', {'task': task})