from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from users.models import User


@admin.register(User)
class IshemaUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        (
            "IshemaLink",
            {
                "fields": (
                    "role",
                    "phone_number",
                    "sector",
                    "is_verified",
                    "phone_verified",
                    "nid_verified",
                    "nid_number",
                    "tax_id",
                    "consent_version",
                    "consent_at",
                )
            },
        ),
    )
