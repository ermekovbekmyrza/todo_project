from django.shortcuts import render, redirect, get_object_or_404
from .models import Task, STATUS_CHOICES
from django.urls import reverse

def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'task_list.html', {'tasks': tasks})

def task_add(request):
    if request.method == 'POST':
        description = request.POST.get('description')
        details = request.POST.get('details') or None
        status = request.POST.get('status', 'new')
        due_date = request.POST.get('due_date') or None
        Task.objects.create(
            description=description,
            details=details,
            status=status,
            due_date=due_date
        )
        return redirect(reverse('task_list'))
    return render(request, 'task_add.html', {'status_choices': STATUS_CHOICES})

def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect(reverse('task_list'))

def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    return render(request, 'task_detail.html', {'task': task})
