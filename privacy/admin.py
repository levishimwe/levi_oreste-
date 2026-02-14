from django.contrib import admin

from privacy.models import AuditLog


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ("user", "action", "path", "object_id", "created_at")
