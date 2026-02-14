from __future__ import annotations

from django.conf import settings
from django.db import models
from ishemalink.fields import EncryptedTextField


class Shipment(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    sector = models.CharField(max_length=120)
    destination = models.CharField(max_length=200)
    manifest = models.TextField()
    price = models.DecimalField(max_digits=12, decimal_places=2)
    cargo_value = models.DecimalField(max_digits=12, decimal_places=2)
    tax_id = EncryptedTextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
