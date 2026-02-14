from __future__ import annotations

from django.contrib.auth import get_user_model
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from identity.serializers import (
    NIDSerializer,
    OTPVerifySerializer,
    RecoveryConfirmSerializer,
    RecoveryInitiateSerializer,
    RegisterSerializer,
)
from identity.services import generate_otp, otp_expires_at, verify_otp

User = get_user_model()


class RegisterView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        otp = generate_otp(user.id)
        return Response(
            {
                "detail": "Account created. Verify OTP.",
                "otp": otp,
                "expires_at": otp_expires_at(),
            },
            status=status.HTTP_201_CREATED,
        )


class VerifyOtpView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = OTPVerifySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = request.user if request.user.is_authenticated else None
        if not user:
            username = serializer.validated_data.get("username")
            if not username:
                return Response({"detail": "username required"}, status=400)
            user = User.objects.filter(username=username).first()
        if not user:
            return Response({"detail": "Invalid user"}, status=400)
        success = verify_otp(user.id, serializer.validated_data["code"])
        if not success:
            return Response({"detail": "Invalid or expired OTP"}, status=400)
        user.phone_verified = True
        user.mark_verified()
        user.save(update_fields=["phone_verified", "is_verified"])
        return Response({"detail": "OTP verified"})


class NIDVerifyView(APIView):
    def post(self, request):
        serializer = NIDSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        request.user.nid_number = serializer.validated_data["nid_number"]
        request.user.nid_verified = True
        request.user.mark_verified()
        request.user.save(update_fields=["nid_number", "nid_verified", "is_verified"])
        return Response({"detail": "NID verified"})


class RecoveryInitiateView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = RecoveryInitiateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        phone = serializer.validated_data["phone_number"]
        user = User.objects.filter(phone_number=phone).first()
        if not user:
            return Response({"detail": "If account exists, OTP sent"})
        otp = generate_otp(user.id)
        return Response({"detail": "OTP sent", "otp": otp, "expires_at": otp_expires_at()})


class RecoveryConfirmView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = RecoveryConfirmSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = User.objects.filter(username=serializer.validated_data["username"]).first()
        if not user:
            return Response({"detail": "Invalid recovery"}, status=400)
        if not verify_otp(user.id, serializer.validated_data["code"]):
            return Response({"detail": "Invalid or expired OTP"}, status=400)
        user.set_password(serializer.validated_data["new_password"])
        user.save(update_fields=["password"])
        return Response({"detail": "Password reset"})


class StatusView(APIView):
    def get(self, request):
        return Response(
            {
                "is_verified": request.user.is_verified,
                "phone_verified": request.user.phone_verified,
                "nid_verified": request.user.nid_verified,
            }
        )
