"""
Configuraciones de desarrollo.
DJANGO_SETTINGS_MODULE=config.settings.dev
"""
from .base import *  # noqa: F401, F403

DEBUG = True

# Permitir todos los hosts en desarrollo
ALLOWED_HOSTS = ['*']

# Usa SQLite para desarrollo/pruebas rápidas si no hay configuración de PG
try:
    from .base import env
    _db_name = env('DB_NAME', default='')
    if _db_name:
        # PostgreSQL está configurado en .env
        pass
    else:
        # Fallback a SQLite si no hay DB_NAME
        DATABASES = {
            'default': {
                'ENGINE': 'django.db.backends.sqlite3',
                'NAME': BASE_DIR / 'db.sqlite3',
            }
        }
        print("⚠️  AVISO: Usando SQLite (no se encontró DB_NAME en .env)")
except Exception as e:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }
    print(f"⚠️  AVISO: Error cargando DB desde .env, usando SQLite. Error: {e}")


# Correo electrónico — print to console instead of sending
EMAIL_BACKEND = 'django.core.mail.backends.console.Correo electrónicoBackend'

# Django Debug Toolbar (opcional — instalar por separado)
# INSTALLED_APPS += ['debug_toolbar']
# MIDDLEWARE = ['debug_toolbar.middleware.DebugToolbarMiddleware'] + MIDDLEWARE
# INTERNAL_IPS = ['127.0.0.1']

# Desactivar manifiesto WhiteNoise en dev (acelera el servicio de archivos estáticos)
STORAGES = {
    'staticfiles': {
        'BACKEND': 'django.contrib.staticfiles.storage.StaticFilesStorage',
    },
    'default': {
        'BACKEND': 'django.core.files.storage.FileSystemStorage',
    },
}
