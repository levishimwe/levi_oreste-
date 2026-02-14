from __future__ import annotations

from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


class IshemaTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token["user_type"] = user.role
        token["username"] = user.username
        return token
