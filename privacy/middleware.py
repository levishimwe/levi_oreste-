from __future__ import annotations

from django.http import HttpRequest, HttpResponse

from privacy.models import AuditLog


SENSITIVE_PATHS = [
    "/api/shipments/",
    "/api/privacy/my-data/",
    "/api/compliance/audit-logs/",
    "/api/gov/manifests/",
]


class AuditLogMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse:
        response = self.get_response(request)
        if request.method == "GET" and request.user.is_authenticated:
            if any(request.path.startswith(path) for path in SENSITIVE_PATHS):
                object_id = request.GET.get("id", "")
                if request.path.startswith("/api/shipments/"):
                    parts = [part for part in request.path.split("/") if part]
                    if parts and parts[-1].isdigit():
                        object_id = parts[-1]
                AuditLog.objects.create(
                    user=request.user,
                    action="view",
                    path=request.path,
                    object_id=object_id,
                )
        return response
