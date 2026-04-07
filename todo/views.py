from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

def index(request):
    tasks = Task.objects.all()

    if request.method == "POST":
        title = request.POST.get("title")

        Task.objects.create(title=title)
        return redirect("/")
    
    return render(request, "todo/index.html", {"tasks": tasks})

def complete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.completed = not task.completed
    task.save()
    return redirect('/')

def delete_task(request, task_id):
    task = get_object_or_404(Task, task_id)

    task.delete()
    return redirect('/')



