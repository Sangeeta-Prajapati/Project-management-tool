from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Project, Task
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid credentials')
    return render(request, 'tasks/login.html')

@login_required
def dashboard(request):
    # Use distinct() to avoid duplicates and optimize queries
    projects = Project.objects.filter(
        created_by=request.user
    ).select_related('created_by').prefetch_related('assignees').distinct()
    
    return render(request, 'tasks/dashboard.html', {'projects': projects})

@login_required
def project_tasks(request, project_id):
    project = get_object_or_404(Project, id=project_id, created_by=request.user)
    tasks = Task.objects.filter(project=project)
    projects = Project.objects.filter(created_by=request.user)
    
    context = {
        'project': project,
        'tasks': tasks,
        'projects': projects,
        'todo_tasks': tasks.filter(status='todo'),
        'in_progress_tasks': tasks.filter(status='in_progress'),
        'completed_tasks': tasks.filter(status='completed'),
    }
    return render(request, 'tasks/project_tasks.html', context)

@login_required
def create_project(request):
    if request.method == 'POST':
        name = request.POST['name']
        description = request.POST.get('description', '')
        status = request.POST.get('status', 'planning')
        priority = request.POST.get('priority', 'medium')
        start_date = request.POST.get('start_date') or None
        due_date = request.POST.get('due_date') or None
        tags = request.POST.get('tags', '')
        add_at_top = request.POST.get('add_at_top') == 'on'
        assignee_ids = request.POST.getlist('assignees')
        
        project = Project.objects.create(
            name=name,
            description=description,
            status=status,
            priority=priority,
            start_date=start_date,
            due_date=due_date,
            tags=tags,
            add_at_top=add_at_top,
            created_by=request.user
        )
        
        # Add assignees
        if assignee_ids:
            project.assignees.set(assignee_ids)
        
        messages.success(request, f'Project "{name}" created successfully!')
        return redirect('dashboard')
    
    users = User.objects.all()
    return render(request, 'tasks/create_project.html', {'users': users})

@login_required
def edit_project(request, project_id):
    project = get_object_or_404(Project, id=project_id, created_by=request.user)
    
    if request.method == 'POST':
        project.name = request.POST['name']
        project.description = request.POST.get('description', '')
        project.status = request.POST.get('status', 'planning')
        project.priority = request.POST.get('priority', 'medium')
        project.start_date = request.POST.get('start_date') or None
        project.due_date = request.POST.get('due_date') or None
        project.tags = request.POST.get('tags', '')
        project.add_at_top = request.POST.get('add_at_top') == 'on'
        
        # Update assignees
        assignee_ids = request.POST.getlist('assignees')
        project.assignees.set(assignee_ids)
        
        project.save()
        messages.success(request, f'Project "{project.name}" updated successfully!')
        return redirect('dashboard')
    
    users = User.objects.all()
    return render(request, 'tasks/edit_project.html', {'project': project, 'users': users})

@login_required
def delete_project(request, project_id):
    project = get_object_or_404(Project, id=project_id, created_by=request.user)
    
    if request.method == 'POST':
        project_name = project.name
        project.delete()
        messages.success(request, f'Project "{project_name}" deleted successfully!')
        return redirect('dashboard')
    
    return render(request, 'tasks/delete_project.html', {'project': project})

@login_required
def create_task(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    if request.method == 'POST':
        title = request.POST['title']
        description = request.POST.get('description', '')
        assigned_to_id = request.POST['assigned_to']
        due_date = request.POST.get('due_date') or None
        assigned_to = User.objects.get(id=assigned_to_id)
        
        Task.objects.create(
            title=title,
            description=description,
            project=project,
            assigned_to=assigned_to,
            created_by=request.user,
            due_date=due_date
        )
        messages.success(request, f'Task "{title}" created successfully!')
        return redirect('project_tasks', project_id=project_id)
    
    users = User.objects.all()
    return render(request, 'tasks/create_task.html', {'project': project, 'users': users})

@login_required
def edit_task(request, project_id, task_id):
    project = get_object_or_404(Project, id=project_id, created_by=request.user)
    task = get_object_or_404(Task, id=task_id, project=project)
    
    if request.method == 'POST':
        task.title = request.POST['title']
        task.description = request.POST.get('description', '')
        task.status = request.POST.get('status', 'todo')
        task.due_date = request.POST.get('due_date') or None
        
        assigned_to_id = request.POST.get('assigned_to')
        if assigned_to_id:
            task.assigned_to = User.objects.get(id=assigned_to_id)
        
        task.save()
        messages.success(request, f'Task "{task.title}" updated successfully!')
        return redirect('project_tasks', project_id=project_id)
    
    users = User.objects.all()
    return render(request, 'tasks/edit_task.html', {'project': project, 'task': task, 'users': users})

@login_required
def delete_task(request, project_id, task_id):
    project = get_object_or_404(Project, id=project_id, created_by=request.user)
    task = get_object_or_404(Task, id=task_id, project=project)
    
    if request.method == 'POST':
        task_title = task.title
        task.delete()
        messages.success(request, f'Task "{task_title}" deleted successfully!')
        return redirect('project_tasks', project_id=project_id)
    
    return render(request, 'tasks/delete_task.html', {'project': project, 'task': task})

@login_required
def update_task_status(request, project_id, task_id):
    project = get_object_or_404(Project, id=project_id, created_by=request.user)
    task = get_object_or_404(Task, id=task_id, project=project)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in ['todo', 'in_progress', 'completed']:
            task.status = new_status
            task.save()
            messages.success(request, f'Task "{task.title}" moved to {task.get_status_display()}!')
    
    return redirect('project_tasks', project_id=project_id)

@login_required
def logout_view(request):
    logout(request)
    messages.success(request, 'You have been successfully logged out!')
    return redirect('login')

# API endpoints for AJAX operations
@login_required
@require_POST
def delete_project_ajax(request, project_id):
    try:
        project = get_object_or_404(Project, id=project_id, created_by=request.user)
        project_name = project.name
        project.delete()
        return JsonResponse({'success': True, 'message': f'Project "{project_name}" deleted successfully!'})
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)})

@login_required
@require_POST
def delete_task_ajax(request, project_id, task_id):
    try:
        project = get_object_or_404(Project, id=project_id, created_by=request.user)
        task = get_object_or_404(Task, id=task_id, project=project)
        task_title = task.title
        task.delete()
        return JsonResponse({'success': True, 'message': f'Task "{task_title}" deleted successfully!'})
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)})