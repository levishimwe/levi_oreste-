from __future__ import annotations

from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

from users.models import User


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    phone_number = serializers.CharField()
    consent_version = serializers.CharField(required=False, allow_blank=True)

    class Meta:
        model = User
        fields = [
            "username",
            "email",
            "password",
            "phone_number",
            "role",
            "consent_version",
        ]

    def validate_password(self, value: str) -> str:
        validate_password(value)
        return value

    def validate_phone_number(self, value: str) -> str:
        if not value.startswith("+250"):
            raise serializers.ValidationError("Phone must start with +250")
        return value

    def create(self, validated_data):
        password = validated_data.pop("password")
        consent_version = validated_data.pop("consent_version", "")
        user = User(**validated_data)
        user.set_password(password)
        if consent_version:
            user.consent_version = consent_version
            from django.utils import timezone

            user.consent_at = timezone.now()
        user.save()
        return user


class OTPVerifySerializer(serializers.Serializer):
    username = serializers.CharField(required=False)
    code = serializers.CharField(min_length=6, max_length=6)


class NIDSerializer(serializers.Serializer):
    nid_number = serializers.CharField(min_length=16, max_length=16)

    def validate_nid_number(self, value: str) -> str:
        if not value.isdigit():
            raise serializers.ValidationError("NID must be digits only")
        year = int(value[0:4])
        if year < 1900 or year > 2026:
            raise serializers.ValidationError("Invalid birth year")
        return value


class RecoveryInitiateSerializer(serializers.Serializer):
    phone_number = serializers.CharField()


class RecoveryConfirmSerializer(serializers.Serializer):
    username = serializers.CharField()
    code = serializers.CharField(min_length=6, max_length=6)
    new_password = serializers.CharField(write_only=True)

    def validate_new_password(self, value: str) -> str:
        validate_password(value)
        return value
