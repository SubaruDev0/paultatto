"""
Configuraciones de producción.
DJANGO_SETTINGS_MODULE=config.settings.prod
"""
from .base import *  # noqa: F401, F403

DEBUG = False

# ---------------------------------------------------------------------------
# Seguridad hardening
# ---------------------------------------------------------------------------
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'
SECURE_HSTS_SECONDS = 31536000        # 1 año
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# ---------------------------------------------------------------------------
# Correo electrónico — configure via env in production
# ---------------------------------------------------------------------------
EMAIL_BACKEND = env('EMAIL_BACKEND', default='django.core.mail.backends.smtp.EmailBackend')  # noqa: F405
EMAIL_HOST = env('EMAIL_HOST', default='smtp.gmail.com')          # noqa: F405
EMAIL_PORT = env.int('EMAIL_PORT', default=587)                   # noqa: F405
EMAIL_USE_TLS = env.bool('EMAIL_USE_TLS', default=True)           # noqa: F405
EMAIL_HOST_USER = env('EMAIL_HOST_USER', default='')              # noqa: F405
EMAIL_HOST_PASSWORD = env('EMAIL_HOST_PASSWORD', default='')      # noqa: F405

# ---------------------------------------------------------------------------
# Caché — use file-based cache in production (upgrade to Redis later)
# ---------------------------------------------------------------------------
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.filebased.FileBasedCache',
        'LOCATION': '/var/tmp/kilonova_cache',
    }
}
