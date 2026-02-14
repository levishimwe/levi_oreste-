from django.urls import path

from identity import views

urlpatterns = [
    path("register/", views.RegisterView.as_view()),
    path("verify-otp/", views.VerifyOtpView.as_view()),
    path("kyc/nid/", views.NIDVerifyView.as_view()),
    path("recover/initiate/", views.RecoveryInitiateView.as_view()),
    path("recover/confirm/", views.RecoveryConfirmView.as_view()),
    path("status/", views.StatusView.as_view()),
]
