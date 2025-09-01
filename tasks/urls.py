from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Project CRUD operations
    path('create-project/', views.create_project, name='create_project'),
    path('project/<int:project_id>/', views.project_tasks, name='project_tasks'),
    path('project/<int:project_id>/edit/', views.edit_project, name='edit_project'),
    path('project/<int:project_id>/delete/', views.delete_project, name='delete_project'),
    
    # Task CRUD operations
    path('project/<int:project_id>/create-task/', views.create_task, name='create_task'),
    path('project/<int:project_id>/task/<int:task_id>/edit/', views.edit_task, name='edit_task'),
    path('project/<int:project_id>/task/<int:task_id>/delete/', views.delete_task, name='delete_task'),
    path('project/<int:project_id>/task/<int:task_id>/update-status/', views.update_task_status, name='update_task_status'),
    
    # AJAX endpoints
    path('project/<int:project_id>/delete-ajax/', views.delete_project_ajax, name='delete_project_ajax'),
    path('project/<int:project_id>/task/<int:task_id>/delete-ajax/', views.delete_task_ajax, name='delete_task_ajax'),
]
