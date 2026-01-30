from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from rest_framework.authtoken.models import Token
from django.db import connections
from .serializers import RegisterSerializer, VerifyNIDSerializer, UserSerializer
from .validators import validate_nid
from .models import User


class APIRoot(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        return Response({'name': 'IshemaLink API', 'version': 'v1'})


class StatusView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        try:
            # check DB connection
            connections['default'].cursor()
            db_ok = True
        except Exception:
            db_ok = False
        return Response({'status': 'ok', 'db': db_ok})


class RegisterView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        token, _ = Token.objects.get_or_create(user=user)
        data = UserSerializer(user).data
        data.update({'token': token.key})
        return Response(data, status=status.HTTP_201_CREATED)


class VerifyNIDView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = VerifyNIDSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        nid = serializer.validated_data['nid']
        valid = validate_nid(nid)
        if not valid:
            return Response({'valid': False, 'error': 'Invalid NID format. Must be 16 numeric digits starting with 1.'}, status=400)
        return Response({'valid': True})


class MeView(APIView):
    def get(self, request):
        user = request.user
        if not user or not user.is_authenticated:
            return Response({'detail': 'Authentication credentials were not provided.'}, status=401)
        return Response(UserSerializer(user).data)


class AgentOnboardView(APIView):
    def post(self, request):
        data = request.data.copy()
        data['user_type'] = User.USER_TYPE_AGENT
        serializer = RegisterSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(UserSerializer(user).data, status=201)
