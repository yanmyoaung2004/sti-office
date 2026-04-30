from django.db import models
from django.contrib.auth.models import AbstractUser
from core.models import BaseIDModel
from core.constants import USER_ROLES, DEPARTMENT_NAMES


class Department(BaseIDModel):
    name = models.CharField(max_length=20, choices=DEPARTMENT_NAMES, unique=True)

    def __str__(self):
        return self.get_name_display()

    class Meta:
        verbose_name = "Department"
        verbose_name_plural = "Departments"

class Role(BaseIDModel):
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=50, unique=True)

    class Meta:
        verbose_name = "Role"
        verbose_name_plural = "Roles"


class RolePermission(BaseIDModel):
    role = models.CharField(max_length=20, choices=USER_ROLES)
    module = models.CharField(max_length=50)  # student, finance, exam, etc.
    action = models.CharField(max_length=20)  # view, create, update, approve

    def __str__(self):
        return f"{self.get_role_display()} - {self.module} - {self.action}"

    class Meta:
        verbose_name = "Role Permission"
        verbose_name_plural = "Role Permissions"
        unique_together = ('role', 'module', 'action')


class User(AbstractUser, BaseIDModel):
    email = models.EmailField(unique=True)
    role = models.ForeignKey(Role, on_delete=models.PROTECT, null=True, related_name='users')
    department = models.ForeignKey(Department, on_delete=models.PROTECT, null=True, blank=True)

    # Override username field to use email
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    
    # Fix reverse accessor clashes with auth.User
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='custom_user_set',
        blank=True,
        help_text='The groups this user belongs to.',
        verbose_name='groups',
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='custom_user_permissions_set',
        blank=True,
        help_text='Specific permissions for this user.',
        verbose_name='user permissions',
    )

    def __str__(self):
        return f"{self.get_full_name()} ({self.get_role_display()})"

    class Meta:
        verbose_name = "User"
        verbose_name_plural = "Users"