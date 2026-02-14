from django.urls import path

from rbac import views

urlpatterns = [
    path("roles/", views.RolesView.as_view()),
    path("assign/", views.AssignRoleView.as_view()),
]
