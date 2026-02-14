from __future__ import annotations

from django.contrib.auth.models import AbstractUser
from django.db import models
from ishemalink.fields import EncryptedTextField


class User(AbstractUser):
    ROLE_ADMIN = "admin"
    ROLE_SECTOR_AGENT = "sector_agent"
    ROLE_DRIVER = "driver"
    ROLE_CUSTOMER = "customer"
    ROLE_GOV_OFFICIAL = "gov_official"

    ROLE_CHOICES = [
        (ROLE_ADMIN, "Admin"),
        (ROLE_SECTOR_AGENT, "Sector Agent"),
        (ROLE_DRIVER, "Driver"),
        (ROLE_CUSTOMER, "Customer"),
        (ROLE_GOV_OFFICIAL, "Government Official"),
    ]

    role = models.CharField(max_length=32, choices=ROLE_CHOICES, default=ROLE_CUSTOMER)
    phone_number = models.CharField(max_length=20, blank=True)
    sector = models.CharField(max_length=120, blank=True)
    is_verified = models.BooleanField(default=False)
    phone_verified = models.BooleanField(default=False)
    nid_verified = models.BooleanField(default=False)
    nid_number = EncryptedTextField(blank=True, null=True)
    tax_id = EncryptedTextField(blank=True, null=True)
    consent_version = models.CharField(max_length=32, blank=True)
    consent_at = models.DateTimeField(null=True, blank=True)

    def mark_verified(self) -> None:
        if self.phone_verified and self.nid_verified:
            self.is_verified = True
