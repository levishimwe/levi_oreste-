from __future__ import annotations

from django.contrib.auth import login, logout
from django.core.cache import cache
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from drf_spectacular.utils import OpenApiResponse, extend_schema

from identity.services import otp_verified_key
from users.jwt import IshemaTokenObtainPairSerializer
from users.serializers import PasswordChangeSerializer, SessionLoginSerializer, UserSerializer
from users.throttles import LoginRateThrottle


class SessionLoginView(APIView):
    permission_classes = [permissions.AllowAny]
    throttle_classes = [LoginRateThrottle]

    @extend_schema(
        responses={
            200: OpenApiResponse(description="Logged in"),
            401: OpenApiResponse(description="Unauthorized"),
            429: OpenApiResponse(description="Rate limit exceeded"),
        }
    )
    def post(self, request):
        serializer = SessionLoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data["user"]
        login(request, user)
        return Response({"detail": "logged-in", "auth": "session"})


class LogoutView(APIView):
    @extend_schema(
        responses={
            200: OpenApiResponse(description="Logged out"),
            401: OpenApiResponse(description="Unauthorized"),
        }
    )
    def post(self, request):
        if hasattr(request, "user") and request.user.is_authenticated:
            logout(request)
        refresh = request.data.get("refresh")
        if refresh:
            try:
                token = RefreshToken(refresh)
                token.blacklist()
            except Exception:
                return Response({"detail": "Invalid refresh"}, status=400)
        return Response({"detail": "logged-out"})


class WhoAmIView(APIView):
    @extend_schema(
        responses={
            200: OpenApiResponse(description="Current user"),
            401: OpenApiResponse(description="Unauthorized"),
        }
    )
    def get(self, request):
        if not request.user.is_authenticated:
            return Response({"detail": "Unauthorized"}, status=status.HTTP_401_UNAUTHORIZED)
        data = UserSerializer(request.user).data
        data["auth_method"] = getattr(request, "auth_method", "unknown")
        return Response(data)


class PasswordChangeView(APIView):
    @extend_schema(
        responses={
            200: OpenApiResponse(description="Password changed"),
            403: OpenApiResponse(description="OTP required"),
            401: OpenApiResponse(description="Unauthorized"),
        }
    )
    def post(self, request):
        serializer = PasswordChangeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = request.user
        if not user.check_password(serializer.validated_data["old_password"]):
            return Response({"detail": "Wrong password"}, status=400)
        if not cache.get(otp_verified_key(user.id)):
            return Response({"detail": "OTP required"}, status=status.HTTP_403_FORBIDDEN)
        user.set_password(serializer.validated_data["new_password"])
        user.save(update_fields=["password"])
        cache.delete(otp_verified_key(user.id))
        return Response({"detail": "password-changed"})


class IshemaTokenObtainPairView(TokenObtainPairView):
    serializer_class = IshemaTokenObtainPairSerializer
    throttle_classes = [LoginRateThrottle]


class IshemaTokenRefreshView(TokenRefreshView):
    pass
