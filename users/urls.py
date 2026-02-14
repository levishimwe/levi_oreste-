from django.urls import path

from users import views

urlpatterns = [
    path("login/session/", views.SessionLoginView.as_view()),
    path("logout/", views.LogoutView.as_view()),
    path("token/obtain/", views.IshemaTokenObtainPairView.as_view()),
    path("token/refresh/", views.IshemaTokenRefreshView.as_view()),
    path("whoami/", views.WhoAmIView.as_view()),
    path("password/change/", views.PasswordChangeView.as_view()),
]
