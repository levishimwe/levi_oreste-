from __future__ import annotations

from typing import Optional, Tuple

from django.contrib.auth.models import AbstractBaseUser
from rest_framework.authentication import BaseAuthentication, SessionAuthentication
from rest_framework.request import Request
from rest_framework_simplejwt.authentication import JWTAuthentication


class HybridAuthentication(BaseAuthentication):
    def __init__(self) -> None:
        self.session_auth = SessionAuthentication()
        self.jwt_auth = JWTAuthentication()

    def authenticate(
        self, request: Request
    ) -> Optional[Tuple[AbstractBaseUser, object]]:
        session_result = self.session_auth.authenticate(request)
        if session_result:
            request.auth_method = "session"
            return session_result

        jwt_result = self.jwt_auth.authenticate(request)
        if jwt_result:
            request.auth_method = "jwt"
            return jwt_result

        return None
