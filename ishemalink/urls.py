from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from privacy.views import AuditLogsView, ComplianceReportView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="docs"),
    path("api/auth/", include("users.urls")),
    path("api/identity/", include("identity.urls")),
    path("api/privacy/", include("privacy.urls")),
    path("api/rbac/", include("rbac.urls")),
    path("api/", include("shipments.urls")),
    path("api/compliance/audit-logs/", AuditLogsView.as_view()),
    path("api/compliance/report/", ComplianceReportView.as_view()),
]
