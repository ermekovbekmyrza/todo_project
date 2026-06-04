from django.shortcuts import render, redirect, get_object_or_404
from .models import Task, STATUS_CHOICES
from django.urls import reverse
from .forms import TaskForm

def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'task_list.html', {'tasks': tasks})

def task_add(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            Task.objects.create(
                description=form.cleaned_data['description'],
                details=form.cleaned_data['details'],
                status=form.cleaned_data['status'],
                due_date=form.cleaned_data['due_date']
            )
            return redirect(reverse('task_list'))
    else:
        form = TaskForm()
    return render(request, 'task_add.html', {'form': form})

def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task.description = form.cleaned_data['description']
            task.details = form.cleaned_data['details']
            task.status = form.cleaned_data['status']
            task.due_date = form.cleaned_data['due_date']
            task.save()
            return redirect(reverse('task_detail', args=[task.pk]))
    else:
        form = TaskForm(initial={
            'description': task.description,
            'details': task.details,
            'status': task.status,
            'due_date': task.due_date
        })
    return render(request, 'task_edit.html', {'form': form, 'task': task})

def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete()
        return redirect(reverse('task_list'))
    return render(request, 'task_confirm_delete.html', {'task': task})

def task_mass_delete(request):
    if request.method == 'POST':
        ids = request.POST.getlist('task_ids')
        Task.objects.filter(pk__in=ids).delete()
    return redirect(reverse('task_list'))


def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    return render(request, 'task_detail.html', {'task': task})
