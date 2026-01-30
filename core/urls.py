from django.urls import path
from .views import APIRoot, StatusView, RegisterView, VerifyNIDView, MeView, AgentOnboardView

urlpatterns = [
    path('', APIRoot.as_view(), name='api-root'),
    path('status/', StatusView.as_view(), name='api-status'),
    path('auth/register/', RegisterView.as_view(), name='auth-register'),
    path('auth/verify-nid/', VerifyNIDView.as_view(), name='verify-nid'),
    path('users/me/', MeView.as_view(), name='users-me'),
    path('users/agents/onboard/', AgentOnboardView.as_view(), name='agent-onboard'),
]
