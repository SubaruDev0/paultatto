# Guía de proyecto y checklist para adaptar a otro cliente

Este documento explica qué es este proyecto, cómo levantarlo y, sobre todo, qué datos/archivos cambiar o revisar cuando se adapta el proyecto para otro cliente.

> Ubicación del archivo: `CLIENT_SETUP.md` (raíz del repositorio)

## Resumen rápido

Proyecto: SaaS Reutilizable (Django)
Tecnologías principales:
- Python 3.12+ (se recomienda 3.10–3.12)
- Django (versión según `requirements.txt`)
- PostgreSQL (configurado por defecto en `config/settings/base.py`)
- WhiteNoise para servir archivos estáticos en producción

El proyecto está organizado como una colección de apps Django en `apps/` y una carpeta `config/` con las settings y WSGI/ASGI.

## Estructura importante (rutas clave)

- `manage.py` — comando principal de Django
- `requirements.txt` — dependencias Python
- `db.sqlite3` — base de datos SQLite (aparente para desarrollo; producción usa PostgreSQL según settings)
- `config/` — configuración del proyecto
  - `config/settings/base.py` — settings comunes (principalmente lo que se debe revisar)
  - `config/settings/dev.py` — settings para desarrollo (lee `base.py`)
  - `config/settings/prod.py` — settings para producción
  - `config/wsgi.py` — WSGI entrypoint
  - `config/asgi.py` — ASGI entrypoint
- `apps/` — apps Django (core, branding, theme, services, scheduling, booking, pages, etc.)
  - `apps/branding/` — modelos y admin para datos de marca (logos, nombre, etc.)
  - `apps/theme/` — configuraciones visuales (colores, estilos de tema)
  - `apps/services/` — catálogo de servicios que ofrece el cliente
  - `apps/scheduling/` — reglas de horario y disponibilidad
  - `apps/core/` — lógica central, context processors (`apps/core/context_processors.py`) que inyectan `site_config` y `theme_config` a las plantillas
- `templates/` — plantillas HTML
- `static/` — archivos estáticos (CSS, JS, imágenes)

## Archivos y valores que debes cambiar para otro cliente

A continuación indico dónde están los datos que comúnmente cambian por cliente y cómo editarlos.

1) Variables de entorno — `.env`
- Ubicación sugerida: raíz del proyecto (`BASE_DIR / '.env'`) y cargado por `config/settings/base.py`.
- Variables típicas a configurar:
  - `SECRET_KEY` — clave secreta de Django (generar nueva para cada cliente)
  - `DEBUG` — `True` para desarrollo, `False` para producción
  - `ALLOWED_HOSTS` — dominio(s) donde se desplegará la app (ej. `example.com`)
  - `DASHBOARD_USERNAME` — usuario para el nuevo `/dashboard/` (por defecto `admin`)
  - `DASHBOARD_PASSWORD` — contraseña para el `/dashboard/` (por defecto `admin123`)
  - `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` — credenciales de la base de datos PostgreSQL
  - `DEFAULT_FROM_EMAIL` — email desde el cual se envían correos
  - `BOOKING_NOTIFICATION_EMAIL` — correo que recibirá avisos de nuevas reservas (fallback si no está configurado en branding)

2) Configuraciones de Django — `config/settings/base.py` (y `dev.py`/`prod.py`)
- `LANGUAGE_CODE` — idioma por defecto (ej. `es-cl`) si necesitas cambiar idioma
- `TIME_ZONE` — zona horaria del cliente (ej. `America/Santiago`)
- `DATABASES` — cambiar a los parámetros del cliente si usa PostgreSQL
- `STATIC_ROOT` / `MEDIA_ROOT` — rutas para archivos estáticos y media en producción
- `DEFAULT_FROM_EMAIL` — correo predeterminado
- `CACHES` — si requieren otra estrategia de cache

3) Branding (logos, nombre, contacto)
- Carpeta y modelos: `apps/branding/models.py` (revisa este archivo para campos disponibles: nombre de empresa, logo, eslogan, redes sociales, teléfono)
- También incluye campos de ubicación y contacto para reservas: `map_embed_url`, `map_label`, `booking_notification_email`
- Admin: `apps/branding/admin.py` para ver cómo se registran
- Imágenes estáticas: `static/img/` (ej. `logo.png`) — reemplaza con los logos del cliente
- Plantillas que muestran la información: `templates/base.html` y otras (buscar `site_config` en templates)

4) Tema y apariencia
- `apps/theme/models.py` — campos para colores, estilos, tipografía
- CSS: `static/css/main.css` y cualquier variable CSS o archivos SASS si existen
- `apps/core/context_processors.py` — inyecta la configuración del tema a las plantillas

5) Servicios y catálogo
- Modelos y carga: `apps/services/models.py` y las vistas en `apps/services/views.py` o `apps/services/admin.py`
- Para editar/crear servicios a nivel de cliente puedes usar Django admin o modificar `apps/services/fixtures/` si existen fixtures
- Revisa el comando de semillas: `apps/core/management/commands/seed_initial_data.py` (o ruta similar) para datos iniciales creados automáticamente

6) Horarios y reglas de reserva
- `apps/scheduling/models.py` y `apps/scheduling/utils.py` — contiene la lógica de disponibilidad y horarios de trabajo
- Para configurar horario de trabajo (por ejemplo Lunes–Sábado) edita los objetos en el admin o los valores en el archivo de semillas

7) Contenido de páginas y textos
- `templates/landing/index.html`, `templates/base.html`, `templates/booking/*` — editar copy/markup para el cliente
- `apps/pages/models.py` — si hay un CMS simple para páginas, editar desde admin

8) Emails y notificaciones
- Revisa `apps/core` o cualquier `emails.py`/`tasks.py` donde se definan plantillas de correo
- Flujo actual: al crear una reserva se envía correo al tatuador y al cliente (`apps/booking/emails.py`)
- Configuración de SMTP se gestiona desde `.env` (`EMAIL_BACKEND`, `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_USE_TLS`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `DEFAULT_FROM_EMAIL`)

9) Integraciones externas
- Busca en el código referencias a claves de API (Google Maps, pasarelas de pago, servicios de email). Estas deberían configurarse por cliente en `.env`.

## Pasos para configurar y levantar (para desarrollo)

1. Clonar el repo y entrar al directorio del proyecto
2. Crear y activar un virtualenv (recomendado: venv)

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

3. Copiar `.env.example` a `.env` si existe; si no, crear `.env` con las variables mínimas (ver ejemplo abajo)
4. Ejecutar migraciones y cargar datos iniciales

```bash
python3 manage.py migrate
python3 manage.py seed_initial_data   # carga datos por defecto (servicios, site config, tema...)
python3 manage.py createsuperuser
python3 manage.py runserver
```

> Nota: si `python3` no apunta a la versión que usas en tu venv, usa el ejecutable correcto (p. ej. `venv/bin/python`).

## Ejemplo mínimo de `.env`

```
SECRET_KEY=django-insecure-REEMPLAZAR
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DB_NAME=kilonova_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
DEFAULT_FROM_EMAIL=noreply@example.com
```

Asegúrate de **no** subir `.env` con secretos al control de versiones.

## Recomendaciones para producción

- Poner `DEBUG=False` y configurar `ALLOWED_HOSTS` con el/los dominios del cliente.
- Usar PostgreSQL en lugar de SQLite: configurar `DATABASES` con variables de entorno.
- Ejecutar `python3 manage.py collectstatic` y servir estáticos con WhiteNoise o mediante un servidor estático (Nginx + Private storage)
- Usar Gunicorn + Nginx como proxy reverso. `config/wsgi.py` ya existe para Gunicorn.
- Añadir certificados TLS (Let's Encrypt) para el dominio.
- Revisar `STORAGES` en `base.py` si desea usar S3 u otro backend de almacenamiento.

## Deploy checklist (rápido)
- [ ] Actualizar `.env` con variables de producción
- [ ] Ajustar `config/settings/prod.py` si hay parámetros extra
- [ ] Migrar DB: `python3 manage.py migrate`
- [ ] Cargar datos iniciales si aplica: `python3 manage.py seed_initial_data`
- [ ] `python3 manage.py collectstatic --noinput`
- [ ] Reiniciar Gunicorn / servicio

## Dashboard de Administración Reutilizable

Se ha agregado un dashboard en `/dashboard/` que permite al cliente gestionar su contenido sin entrar al admin de Django.

- URL: `http://localhost:8000/dashboard/`
- Autorización: Requiere usuario y contraseña definidos en el `.env` (`DASHBOARD_USERNAME` / `DASHBOARD_PASSWORD`).
- Este dashboard hereda la misma estética (branding y tema) configurada para el sitio.

### Funcionalidades del dashboard

| Sección | Acciones disponibles |
|---------|---------------------|
| **Publicaciones** | Listar, crear, editar, publicar/despublicar y eliminar posts |
| **Servicios** | Crear, editar y eliminar servicios (nombre, descripción, precio, imagen, duración) |
| **Precios por fecha** | Agregar reglas de precio dinámico por rango de fechas a cada servicio |
| **Cupones** | Crear y gestionar cupones de descuento (porcentaje o monto fijo) |

### Sistema de precios dinámicos

Cada servicio puede tener múltiples **reglas de precio por rango de fecha** (`ServicioPrecioFecha`). Al momento de reservar, el sistema calcula automáticamente el precio vigente según la fecha elegida.

- Si no existe ninguna regla activa para esa fecha → se usa el **precio base** del servicio.
- Las reglas se gestionan desde `/dashboard/` → editar servicio → sección "Precios por rango de fecha".

Ejemplo:
```
Asesoría Visagista:
  - Precio base: $50.000
  - Regla Febrero 2026: 01/02/2026 → 28/02/2026 = $45.000
  - Regla Marzo-Diciembre 2026: 01/03/2026 → 31/12/2026 = $50.000
```

### Sistema de cupones

Los cupones se crean en `/dashboard/` → sección "Cupones". El cliente los ingresa en el **paso 3 del booking** (confirmación).

Campos de un cupón:
- **Código**: texto que ingresará el cliente (ej. `MARZO10`). Se guarda en mayúsculas.
- **Tipo**: porcentaje (%) o monto fijo (CLP).
- **Valor**: número del descuento.
- **Válido desde / hasta**: fechas opcionales de vigencia.
- **Usos máximos**: `0` = ilimitado.
- **Activo**: switch para activar/desactivar sin eliminar.

El descuento se aplica **sobre el precio dinámico** vigente para la fecha elegida.

## Mejoras UI/UX y flujo aplicadas (febrero 2026)

Se aplicaron ajustes de interfaz y comportamiento para corregir contraste, usabilidad y consistencia visual:

1. **Reseñas desactivadas en frontend**
- Se eliminó la navegación de reseñas del header, menú móvil y footer.
- Se removió la sección de testimonios en la landing.

2. **Cards de servicios clickeables completas**
- En `/#servicios`, ahora toda la card abre el flujo de agendamiento (no solo el botón).

3. **Novedades con contraste correcto**
- Se reemplazaron tarjetas claras por estilos basados en tema (superficies oscuras y textos legibles).
- Se actualizó tanto landing como listado y detalle de novedades:
  - `templates/landing/index.html`
  - `templates/posts/list.html`
  - `templates/posts/detail.html`

4. **Formularios del dashboard sin paneles blancos**
- Se unificó estilo oscuro para:
  - Crear/editar post
  - Crear/editar servicio
  - Crear/editar cupón
  - Crear regla de precio por fecha
- Archivos clave:
  - `templates/dashboard/post_form.html`
  - `templates/dashboard/servicio_form.html`
  - `templates/dashboard/coupon_form.html`
  - `templates/dashboard/precio_fecha_form.html`
  - `static/css/main.css` (nuevas clases `dashboard-*`)

5. **Cupón: UX dinámica y validación real**
- Al elegir **%**:
  - Placeholder: `Introduce el % de descuento`
  - Máximo: `100`
- Al elegir **valor fijo**:
  - Placeholder: `Introduce el valor de descuento`
  - Máximo: precio base del servicio activo más alto.
- Además se validó en backend para impedir descuentos fuera de regla.
- Archivos: `templates/dashboard/coupon_form.html`, `apps/dashboard/forms.py`, `apps/dashboard/views.py`.

6. **Slug de servicio autocompletado por nombre**
- El slug se autogenera desde el nombre en formulario.
- Si se deja vacío, backend lo genera automáticamente.
- Si existe uno repetido, se agrega sufijo incremental.
- Archivos: `templates/dashboard/servicio_form.html`, `apps/dashboard/forms.py`.

7. **Calendario de paso 2 con visibilidad corregida**
- Se corrigió contraste de días del calendario para evitar números ilegibles.
- Se agregó descripción del servicio en la parte superior del paso de fecha.
- Archivos: `templates/booking/step2_date.html`, `static/css/main.css`, `static/js/booking-calendar.js`.

8. **Limpieza de vistas duplicadas**
- Se eliminaron definiciones duplicadas que pisaban lógica en:
  - `apps/booking/views.py`
  - `apps/dashboard/views.py`
- Esto asegura que el flujo de cupones/precios y el contexto del dashboard funcionen de forma consistente.

9. **Paso de fecha con precio dinámico real**
- El precio mostrado en "Elige una fecha" ahora se actualiza por fecha seleccionada (respeta reglas de `ServicioPrecioFecha`).
- Se eliminó el truncado de la descripción del servicio en ese paso para mostrarla completa.
- Archivos: `apps/booking/views.py`, `templates/booking/step2_date.html`, `static/js/booking-calendar.js`.

10. **Editor de "Sobre mí" desde dashboard**
- Nueva pantalla de edición en `dashboard/sobre-mi/` para actualizar:
  - título
  - descripción
  - imagen
  - hasta 3 redes sociales (nombre + URL)
- La landing renderiza avatar circular y links sociales desde esta configuración.
- Archivos: `apps/dashboard/views.py`, `apps/dashboard/urls.py`, `apps/dashboard/forms.py`,
  `templates/dashboard/about_form.html`, `apps/pages/models.py`, `templates/landing/index.html`.

11. **Imagen del servicio en resumen de reserva (pasos 2 y 3)**
- El flujo de agenda ahora muestra miniatura del servicio:
  - En `Elige una fecha` (`/agenda/<slug>/fecha/`) bajo el título.
  - En `Resumen de tu reserva` de confirmar (`/agenda/<slug>/confirmar/`).
- Si el servicio no tiene imagen, se muestra un fallback visual consistente con el tema.
- Archivos: `templates/booking/step2_date.html`, `templates/booking/step3_confirm.html`, `static/css/main.css`.

## Cómo llevarlo a modo e-commerce (Webpay o similar)

Actualmente el sistema agenda y confirma cita, pero no cobra online por defecto. Para convertirlo en flujo e-commerce:

1. **Modelo de pago**
- Extender `Appointment` con campos como:
  - `payment_status` (`pending`, `authorized`, `failed`, `refunded`)
  - `payment_provider` (`webpay`, `mercadopago`, etc.)
  - `payment_reference` (token/orden/transacción)
  - `paid_amount`

2. **Checkout en paso 3**
- Después de validar cupón y calcular total, crear intención de pago en proveedor.
- Redirigir al checkout del proveedor (Webpay Plus, por ejemplo).

3. **Confirmación asíncrona (return + webhook)**
- Implementar endpoint de retorno y endpoint webhook para confirmar pago real.
- Solo marcar cita como `confirmed` cuando el proveedor confirme autorización.

4. **Idempotencia y seguridad**
- Guardar y validar `buy_order`, `session_id` y firmas de respuesta.
- Evitar doble confirmación de pago con llaves idempotentes.

5. **UI y operación**
- Mostrar estado de pago en dashboard.
- Permitir reintento de pago si falla.
- Registrar eventos de auditoría (creación intento, autorización, rechazo, reversa).

6. **Webpay (Chile)**
- Integrar SDK oficial de Transbank (modo test y producción).
- Configurar commerce code, API key y URLs de retorno desde variables de entorno (`.env`).
- Probar flujos: aprobado, rechazado, timeout, reintento.

Recomendación: implementar primero el flujo con un solo proveedor (Webpay) y dejar capa de abstracción para sumar otros después.

## Comandos útiles y management commands
- `python3 manage.py migrate` — aplicar migraciones
- `python3 manage.py seed_initial_data` — cargar datos iniciales (servicios, site config, horarios)
- `python3 manage.py createsuperuser` — crear usuario admin
- `python3 manage.py runserver` — levantar servidor de desarrollo
- `python3 manage.py check` — ejecutar chequeos de configuración

### Crear base PostgreSQL desde `.env` (ejemplo)

```bash
source .env
PGPASSWORD="$DB_PASSWORD" psql -h "$DB_HOST" -p "$DB_PORT" -U "$DB_USER" -d postgres \
  -c "SELECT 1 FROM pg_database WHERE datname = '$DB_NAME';"
PGPASSWORD="$DB_PASSWORD" createdb -h "$DB_HOST" -p "$DB_PORT" -U "$DB_USER" "$DB_NAME"
```

## Puntos a revisar por cliente (resumen rápido de cambios)
1. Credenciales y entorno: `.env` (SECRET_KEY, DB_*, DEFAULT_FROM_EMAIL, ALLOWED_HOSTS)
2. Branding: `apps/branding/` y `static/img/` (logos, iconos)
3. Tema: `apps/theme/` (colores, tipografías) y `static/css/`
4. Servicios ofrecidos: `apps/services/` (modelos / admin / semillas)
5. Horarios: `apps/scheduling/` (modelos / utilidades)
6. Contenido web: `templates/` y `apps/pages/`
7. Zona horaria / idioma: `config/settings/base.py` (LANGUAGE_CODE, TIME_ZONE)
8. Integraciones: claves en `.env` (maps, pagos, emails)

## Problemas comunes y soluciones
- "ModuleNotFoundError: No module named 'django'": activa el virtualenv o instala dependencias con `pip install -r requirements.txt`.
- Error de middleware import: si ves `...SeguridadMiddleware...` (traducción al español) reemplazar por `django.middleware.security.SecurityMiddleware` en `config/settings/base.py`. (Esto ya fue corregido en el repo.)
- Contraseñas de superuser rechazadas por validación: puedes optar por pasar la validación con `Bypass password validation and create user anyway? [y/N]` o crear una contraseña fuerte.
- Archivos estáticos no se sirven: ejecutar `collectstatic` y comprobar `STATIC_ROOT` y `STORAGES`.

## Cómo hacer cambios seguros para el cliente
- Crear un branch por cliente o por despliegue: `git checkout -b client/<nombre-cliente>`
- No incluir secretos en el repo. Usar `.env` o un gestor de secretos (Vault, Azure KeyVault, AWS Secrets Manager).
- Documentar en este archivo cualquier configuración por cliente (subir un `CLIENTS.md` si se gestionan muchos clientes).

## Dónde pedir ayuda en el código
- Lógica central y context processors: `apps/core/` (si algo debranding/theme no aparece en templates revisa `context_processors`)
- Datos visibles en el frontend: `templates/` y `static/`
- APIs o vistas: revisar `apps/*/views.py` y `apps/*/urls.py`
- Seeds y scripts: `apps/core/management/commands/seed_initial_data.py`

## Sugerencias adicionales
- Mantener un `env.example` con las claves vacías para facilitar onboarding
- Añadir tests unitarios para lógica crítica (scheduling, disponibilidad)
- Añadir un script de despliegue o playbook (Ansible / Github Actions) que haga: instalar dependencias, ejecutar migraciones, collectstatic, reiniciar servicios

---

Si quieres, puedo:
- Generar un `env.example` con todas las variables detectadas en `config/settings/base.py`.
- Extraer y documentar los campos exactos de `apps/branding/models.py`, `apps/theme/models.py` y `apps/services/models.py` para indicar exactamente qué rellena el cliente en el admin.
- Añadir un `CLIENTS.md` con una checklist por cliente y ejemplos de `.env` por entorno.

Indica cuál de las tareas anteriores quieres que haga a continuación y la ejecuto (por ejemplo: generar `env.example`, documentar modelos específicos o crear scripts de deploy).
