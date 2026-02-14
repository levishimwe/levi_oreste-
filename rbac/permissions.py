from rest_framework import permissions

from users.models import User


class IsSectorAgent(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == User.ROLE_SECTOR_AGENT


class IsGovOfficial(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == User.ROLE_GOV_OFFICIAL


class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user.role == User.ROLE_GOV_OFFICIAL:
            return request.method in permissions.SAFE_METHODS
        if request.user.role == User.ROLE_SECTOR_AGENT:
            return obj.sector == request.user.sector
        if request.method in permissions.SAFE_METHODS:
            return obj.owner_id == request.user.id
        return obj.owner_id == request.user.id
