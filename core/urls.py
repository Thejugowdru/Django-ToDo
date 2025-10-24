from django.urls import path
from . import views

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("task-complete/<int:pk>/",
         views.TaskCompleteView.as_view(), name="complete"),
    path("task-update/<int:pk>/", views.TaskUpdateView.as_view(), name="update"),
    path("task-delete/<int:pk>/", views.TaskDeleteView.as_view(), name="delete"),
]
