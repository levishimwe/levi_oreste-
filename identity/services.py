from __future__ import annotations

import random
from datetime import timedelta

from django.core.cache import cache
from django.utils import timezone

OTP_TTL_SECONDS = 300
OTP_MAX_ATTEMPTS = 5


def otp_cache_key(user_id: int) -> str:
    return f"otp:{user_id}"


def otp_attempts_key(user_id: int) -> str:
    return f"otp-attempts:{user_id}"


def otp_verified_key(user_id: int) -> str:
    return f"otp-verified:{user_id}"


def generate_otp(user_id: int) -> str:
    code = "".join(str(random.randint(0, 9)) for _ in range(6))
    cache.set(otp_cache_key(user_id), code, OTP_TTL_SECONDS)
    return code


def verify_otp(user_id: int, code: str) -> bool:
    attempts = cache.get(otp_attempts_key(user_id), 0)
    if attempts >= OTP_MAX_ATTEMPTS:
        return False
    cache_code = cache.get(otp_cache_key(user_id))
    if not cache_code:
        return False
    if cache_code != code:
        cache.set(otp_attempts_key(user_id), attempts + 1, OTP_TTL_SECONDS)
        return False
    cache.delete(otp_cache_key(user_id))
    cache.delete(otp_attempts_key(user_id))
    cache.set(otp_verified_key(user_id), True, OTP_TTL_SECONDS)
    return True


def otp_verified_recently(user_id: int) -> bool:
    return bool(cache.get(otp_verified_key(user_id)))


def otp_expires_at() -> str:
    return (timezone.now() + timedelta(seconds=OTP_TTL_SECONDS)).isoformat()
