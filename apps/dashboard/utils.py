from django.conf import settings
from django.shortcuts import redirect
from django.urls import reverse
from functools import wraps

def dashboard_auth_required(view_func):
    """
    Decorador para proteger las vistas del dashboard.
    Verifica si el usuario tiene la sesión activa de 'dashboard_logged_in'.
    """
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.session.get('dashboard_logged_in', False):
            return redirect(reverse('dashboard:login'))
        return view_func(request, *args, **kwargs)
    return _wrapped_view

def check_dashboard_credentials(username, password):
    """
    Valida las credenciales ingresadas contra las definidas en settings (.env).
    """
    # En settings.base deberíamos tener estos valores
    DASHBOARD_USERNAME = getattr(settings, 'DASHBOARD_USERNAME', 'admin')
    DASHBOARD_PASSWORD = getattr(settings, 'DASHBOARD_PASSWORD', 'admin123')
    
    return username == DASHBOARD_USERNAME and password == DASHBOARD_PASSWORD
