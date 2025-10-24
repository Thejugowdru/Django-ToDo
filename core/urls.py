from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("task-complete/<int:pk>/", views.task_complete, name="complete"),
    path("task-update/<int:pk>/", views.task_update, name="update"),
    path("task-delete/<int:pk>/", views.task_delete, name="delete"),
]
