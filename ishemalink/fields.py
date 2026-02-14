from __future__ import annotations

from typing import Any

from cryptography.fernet import InvalidToken
from django.db import models

from ishemalink.crypto import get_fernet


class EncryptedTextField(models.TextField):
    def from_db_value(self, value: Any, expression, connection) -> Any:
        if value is None:
            return value
        try:
            return get_fernet().decrypt(value.encode()).decode()
        except (InvalidToken, AttributeError, ValueError):
            return value

    def to_python(self, value: Any) -> Any:
        if value is None:
            return value
        if isinstance(value, str):
            try:
                return get_fernet().decrypt(value.encode()).decode()
            except (InvalidToken, ValueError):
                return value
        return value

    def get_prep_value(self, value: Any) -> Any:
        if value is None:
            return value
        if value == "":
            return value
        raw = value if isinstance(value, str) else str(value)
        return get_fernet().encrypt(raw.encode()).decode()
