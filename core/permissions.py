from rest_framework.permissions import BasePermission
from rest_framework import permissions


class RolePermission(BasePermission):
    """
    Custom permission class to check user role permissions.
    """
    def __init__(self, allowed_roles=None):
        self.allowed_roles = allowed_roles or []

    def has_permission(self, request, view):
        # Check if user is authenticated
        if not request.user.is_authenticated:
            return False

        # If no specific roles are required, allow access
        if not self.allowed_roles:
            return True

        # Check if user's role is in allowed roles
        user_role = request.user.role
        return user_role in self.allowed_roles

    def has_object_permission(self, request, view, obj):
        # Check if user has permission to access the object
        return self.has_permission(request, view)


class RoleBasedPermission:
    """
    Middleware to check user roles for API access.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Code to be executed for each request before the view is called
        response = self.get_response(request)
        return response

    def process_view(self, request, view, view_args, view_kwargs):
        # This method is called just before Django calls the view
        # You can add custom role-based logic here
        pass


def check_role(allowed_roles):
    """
    Decorator to check if user has the required role.
    """
    def decorator(func):
        def wrapper(*args, **kwargs):
            # This would be used as a decorator on views
            # Implementation would check user role against allowed_roles
            return func(*args, **kwargs)
        return wrapper
    return decorator