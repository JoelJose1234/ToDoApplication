  
from django.urls import path
from .views import (HomeView, AboutView, ContactView,)
from django.urls import path
from .views  import(
    UserLoginView, UserLogoutView, SignUpView,TaskListView,TaskDetailView,TaskDeleteView,TaskCreateView,TaskUpdateView
)
urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("about/", AboutView.as_view(), name="about"),
    path("contact/", ContactView.as_view(), name="contact"),
    path("login/", UserLoginView.as_view(), name="login"),
    path("logout/", UserLogoutView.as_view(), name="logout"),
    path("signup/", SignUpView.as_view(), name="signup"),
    path("tasks/", TaskListView.as_view(), name="task-list"),
    path("taskDetail/<int:pk>/",TaskDetailView.as_view(),name = "task-detail"),
     path("tasks/<int:pk>/delete/", TaskDeleteView.as_view(), name="task-delete"),
     path("tasks/add/", TaskCreateView.as_view(), name="task-create"),
    path("taskupdate/<int:pk>/",TaskUpdateView.as_view(),name = "task-update")
]