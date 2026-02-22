from django import forms
from django.core.exceptions import ValidationError
from django.utils.text import slugify
from apps.pages.models import AboutSection
from apps.posts.models import Post
from apps.services.models import Servicio, ServicioPrecioFecha, Coupon


class LoginForm(forms.Form):
    """Formulario simple de login para el dashboard."""
    username = forms.CharField(
        max_length=100,
        label="Nombre de usuario",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Admin Usuario'})
    )
    password = forms.CharField(
        label="Contraseña",
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': '******'})
    )


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content', 'image', 'is_published']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Novedades de Marzo'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
            'is_published': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class ServicioForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['slug'].required = False

    def clean_slug(self):
        slug_value = (self.cleaned_data.get('slug') or '').strip()
        name_value = (self.cleaned_data.get('name') or '').strip()
        slug = slugify(slug_value or name_value)

        if not slug:
            raise ValidationError('Ingresa un nombre válido para generar el slug.')

        existing = Servicio.objects.filter(slug=slug)
        if self.instance.pk:
            existing = existing.exclude(pk=self.instance.pk)

        if existing.exists():
            base_slug = slug
            suffix = 2
            while Servicio.objects.filter(slug=f'{base_slug}-{suffix}').exclude(pk=self.instance.pk).exists():
                suffix += 1
            slug = f'{base_slug}-{suffix}'

        return slug

    class Meta:
        model = Servicio
        fields = ['name', 'slug', 'description', 'duration_minutes', 'price', 'image', 'is_active', 'is_featured', 'order']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Corte según tipo de rostro'}),
            'slug': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'corte-segun-tipo-de-rostro'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 6, 'placeholder': 'Descripción detallada del servicio...'}),
            'duration_minutes': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'is_featured': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'order': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
        }
        labels = {
            'name': 'Nombre del servicio',
            'slug': 'Slug (URL amigable)',
            'description': 'Descripción',
            'duration_minutes': 'Duración (minutos)',
            'price': 'Precio base (CLP)',
            'image': 'Imagen',
            'is_active': '¿Activo?',
            'is_featured': '¿Destacado?',
            'order': 'Orden de aparición',
        }


class ServicioPrecioFechaForm(forms.ModelForm):
    class Meta:
        model = ServicioPrecioFecha
        fields = ['label', 'date_from', 'date_to', 'price']
        widgets = {
            'label': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Precio Febrero'}),
            'date_from': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'date_to': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
        }
        labels = {
            'label': 'Etiqueta',
            'date_from': 'Desde (inclusive)',
            'date_to': 'Hasta (inclusive)',
            'price': 'Precio (CLP)',
        }


class CouponForm(forms.ModelForm):
    def clean_value(self):
        value = self.cleaned_data.get('value')
        discount_type = self.cleaned_data.get('discount_type')

        if value is None:
            return value
        if value <= 0:
            raise ValidationError('El valor del descuento debe ser mayor que 0.')

        if discount_type == Coupon.TYPE_PERCENT and value > 100:
            raise ValidationError('El descuento porcentual no puede superar 100%.')

        if discount_type == Coupon.TYPE_FIXED:
            max_price = Servicio.objects.filter(is_active=True).order_by('-price').values_list('price', flat=True).first()
            if max_price and value > max_price:
                raise ValidationError(f'El descuento en valor no puede superar el precio del servicio ({int(max_price)} CLP).')

        return value

    class Meta:
        model = Coupon
        fields = ['code', 'discount_type', 'value', 'valid_from', 'valid_to', 'max_uses', 'is_active']
        widgets = {
            'code': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. MARZO10', 'style': 'text-transform:uppercase'}),
            'discount_type': forms.Select(attrs={'class': 'form-control'}),
            'value': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'valid_from': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'valid_to': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'max_uses': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        labels = {
            'code': 'Código del cupón',
            'discount_type': 'Tipo de descuento',
            'value': 'Valor (% o CLP)',
            'valid_from': 'Válido desde',
            'valid_to': 'Válido hasta',
            'max_uses': 'Usos máximos (0 = ilimitado)',
            'is_active': '¿Activo?',
        }


class AboutSectionForm(forms.ModelForm):
    class Meta:
        model = AboutSection
        fields = [
            'title',
            'content',
            'image',
            'social_link_1_label',
            'social_link_1_url',
            'social_link_2_label',
            'social_link_2_url',
            'social_link_3_label',
            'social_link_3_url',
            'is_active',
        ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Sobre mí'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 8, 'placeholder': 'Cuéntale a tus clientes quién eres y qué haces...'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
            'social_link_1_label': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Instagram'}),
            'social_link_1_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://instagram.com/tuusuario'}),
            'social_link_2_label': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'TikTok'}),
            'social_link_2_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://tiktok.com/@tuusuario'}),
            'social_link_3_label': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'YouTube'}),
            'social_link_3_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://youtube.com/@canal'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        labels = {
            'title': 'Título de la sección',
            'content': 'Descripción',
            'image': 'Imagen de perfil',
            'social_link_1_label': 'Nombre red social 1',
            'social_link_1_url': 'Link red social 1',
            'social_link_2_label': 'Nombre red social 2',
            'social_link_2_url': 'Link red social 2',
            'social_link_3_label': 'Nombre red social 3',
            'social_link_3_url': 'Link red social 3',
            'is_active': '¿Mostrar sección en la landing?',
        }
