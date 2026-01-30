from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.utils import timezone


class UserManager(BaseUserManager):
    def create_user(self, phone, password=None, **extra_fields):
        if not phone:
            raise ValueError('Users must have a phone number')
        user = self.model(phone=phone, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, phone, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(phone, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    USER_TYPE_AGENT = 'AGENT'
    USER_TYPE_CUSTOMER = 'CUSTOMER'
    USER_TYPE_ADMIN = 'ADMIN'

    USER_TYPE_CHOICES = [
        (USER_TYPE_AGENT, 'Agent'),
        (USER_TYPE_CUSTOMER, 'Customer'),
        (USER_TYPE_ADMIN, 'Admin'),
    ]

    phone = models.CharField(max_length=20, unique=True)
    nid = models.CharField(max_length=32, blank=True, null=True)
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES, default=USER_TYPE_CUSTOMER)
    assigned_sector = models.CharField(max_length=128, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)

    USERNAME_FIELD = 'phone'
    REQUIRED_FIELDS = []

    objects = UserManager()

    def __str__(self):
        return f"{self.phone} ({self.user_type})"
