from __future__ import annotations

from rest_framework import permissions
from rest_framework.response import Response
from rest_framework.views import APIView

from users.models import User


class RolesView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        return Response({"roles": [role for role, _ in User.ROLE_CHOICES]})


class AssignRoleView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request):
        username = request.data.get("username")
        role = request.data.get("role")
        user = User.objects.filter(username=username).first()
        if not user:
            return Response({"detail": "User not found"}, status=404)
        if role not in dict(User.ROLE_CHOICES):
            return Response({"detail": "Invalid role"}, status=400)
        user.role = role
        user.save(update_fields=["role"])
        return Response({"detail": "Role updated"})
