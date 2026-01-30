from rest_framework import serializers
from .models import User
from .validators import validate_rwanda_phone, validate_nid


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('id', 'phone', 'password', 'user_type', 'nid', 'assigned_sector')

    def validate_phone(self, value):
        if not validate_rwanda_phone(value):
            raise serializers.ValidationError('Phone must be in +2507XXXXXXXX format')
        return value

    def validate_nid(self, value):
        if value and not validate_nid(value):
            raise serializers.ValidationError('Invalid NID format. Must be 16 digits starting with 1.')
        return value

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User.objects.create_user(password=password, **validated_data)
        return user


class VerifyNIDSerializer(serializers.Serializer):
    nid = serializers.CharField()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'phone', 'user_type', 'nid', 'assigned_sector')
