"""Servicios app models."""
from django.db import models
from django.utils import timezone
from apps.core.models import TimeStampedModel


class ServicioCategory(TimeStampedModel):
    """Agrupa servicios en categorías mostradas en la página principal."""
    name = models.CharField(max_length=100, verbose_name='Categoría')
    slug = models.SlugField(unique=True)
    icon = models.CharField(
        max_length=50,
        blank=True,
        default='',
        verbose_name='Icono (emoji o código de icono)',
    )
    order = models.PositiveIntegerField(default=0, verbose_name='Orden')

    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'Categoría de servicio'
        verbose_name_plural = 'Categorías de servicios'

    def __str__(self):
        return self.name


class Servicio(TimeStampedModel):
    """Un servicio reservable con precio, duración y una imagen opcional."""
    category = models.ForeignKey(
        ServicioCategory,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='services',
        verbose_name='Categoría',
    )
    name = models.CharField(max_length=150, verbose_name='Nombre')
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True, default='', verbose_name='Descripción')
    duration_minutes = models.PositiveIntegerField(
        default=60,
        verbose_name='Duración (minutos)',
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=0,
        default=0,
        verbose_name='Precio (CLP)',
    )
    image = models.ImageField(
        upload_to='services/',
        blank=True,
        null=True,
        verbose_name='Imagen del servicio',
    )
    is_active = models.BooleanField(default=True, verbose_name='Activo')
    is_featured = models.BooleanField(default=False, verbose_name='Destacado')
    order = models.PositiveIntegerField(default=0, verbose_name='Orden')

    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'Servicio'
        verbose_name_plural = 'Servicios'

    def __str__(self):
        return f'{self.name} ({self.duration_minutes} min — ${self.price})'

    def get_price_for_date(self, target_date):
        """
        Devuelve el precio correspondiente a una fecha concreta.
        Consulta las reglas de precio por rango de fecha; si no hay ninguna
        activa para esa fecha, devuelve el precio base del servicio.
        """
        rule = self.price_rules.filter(
            date_from__lte=target_date,
            date_to__gte=target_date,
        ).order_by('date_from').first()
        return rule.price if rule else self.price


class ServicioPrecioFecha(TimeStampedModel):
    """
    Regla de precio por rango de fechas para un servicio.
    Permite definir que entre fecha_inicio y fecha_fin el precio sea distinto.
    Ej: Asesoría Visagista → hasta 28/02 = $45.000 / desde 01/03 = $50.000
    """
    servicio = models.ForeignKey(
        Servicio,
        on_delete=models.CASCADE,
        related_name='price_rules',
        verbose_name='Servicio',
    )
    label = models.CharField(
        max_length=100,
        blank=True,
        default='',
        verbose_name='Etiqueta (ej. Precio Febrero)',
    )
    date_from = models.DateField(verbose_name='Desde (inclusive)')
    date_to = models.DateField(verbose_name='Hasta (inclusive)')
    price = models.DecimalField(
        max_digits=10,
        decimal_places=0,
        verbose_name='Precio (CLP)',
    )

    class Meta:
        ordering = ['date_from']
        verbose_name = 'Precio por rango de fecha'
        verbose_name_plural = 'Precios por rango de fecha'

    def __str__(self):
        return f'{self.servicio.name} | {self.date_from} → {self.date_to} = ${self.price}'


class Coupon(TimeStampedModel):
    """
    Cupón de descuento que puede crearse desde el dashboard.
    Soporta descuento porcentual (%) o monto fijo (CLP).
    """
    TYPE_PERCENT = 'percent'
    TYPE_FIXED = 'fixed'
    DISCOUNT_TYPES = [
        (TYPE_PERCENT, 'Porcentaje (%)'),
        (TYPE_FIXED, 'Monto fijo (CLP)'),
    ]

    code = models.CharField(
        max_length=30,
        unique=True,
        verbose_name='Código',
        help_text='Código que el cliente ingresará. Ej: MARZO10',
    )
    discount_type = models.CharField(
        max_length=10,
        choices=DISCOUNT_TYPES,
        default=TYPE_FIXED,
        verbose_name='Tipo de descuento',
    )
    value = models.DecimalField(
        max_digits=10,
        decimal_places=0,
        verbose_name='Valor del descuento',
        help_text='Si es porcentaje, ingresa el número (ej. 10 para 10%). Si es fijo, ingresa el monto en CLP.',
    )
    valid_from = models.DateField(
        null=True,
        blank=True,
        verbose_name='Válido desde',
    )
    valid_to = models.DateField(
        null=True,
        blank=True,
        verbose_name='Válido hasta',
    )
    max_uses = models.PositiveIntegerField(
        default=0,
        verbose_name='Usos máximos',
        help_text='0 = ilimitado',
    )
    used_count = models.PositiveIntegerField(default=0, verbose_name='Veces usado', editable=False)
    is_active = models.BooleanField(default=True, verbose_name='Activo')

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Cupón de descuento'
        verbose_name_plural = 'Cupones de descuento'

    def __str__(self):
        return f'{self.code} — {self.get_discount_type_display()} {self.value}'

    def is_valid(self, check_date=None):
        """Devuelve True si el cupón es válido en check_date (default: hoy)."""
        from django.utils import timezone
        today = check_date or timezone.now().date()
        if not self.is_active:
            return False
        if self.valid_from and today < self.valid_from:
            return False
        if self.valid_to and today > self.valid_to:
            return False
        if self.max_uses > 0 and self.used_count >= self.max_uses:
            return False
        return True

    def apply(self, base_price):
        """Calcula el precio final después de aplicar el descuento."""
        if self.discount_type == self.TYPE_PERCENT:
            discount = base_price * (self.value / 100)
        else:
            discount = self.value
        return max(base_price - discount, 0)
