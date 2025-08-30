# accounts/decorators.py
from django.core.exceptions import PermissionDenied
from django.contrib.auth.decorators import login_required
from functools import wraps

def role_required(allowed_roles):
    def decorator(view_func):
        @wraps(view_func)
        @login_required
        def wrapper(request, *args, **kwargs):
            if hasattr(request.user, 'profile'):
                user_role = request.user.profile.role
                if user_role in allowed_roles:
                    return view_func(request, *args, **kwargs)
            raise PermissionDenied("You don't have permission to access this page.")
        return wrapper
    return decorator

def admin_required(view_func):
    return role_required(['admin'])(view_func)

def editor_or_admin_required(view_func):
    return role_required(['admin', 'editor'])(view_func)

def author_or_above_required(view_func):
    return role_required(['admin', 'editor', 'author'])(view_func)