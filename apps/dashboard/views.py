from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from apps.pages.models import AboutSection
from apps.posts.models import Post
from apps.services.models import Coupon, Servicio, ServicioPrecioFecha

from .forms import AboutSectionForm, CouponForm, LoginForm, PostForm, ServicioForm, ServicioPrecioFechaForm
from .utils import check_dashboard_credentials, dashboard_auth_required


def _get_max_service_price():
    max_price = Servicio.objects.filter(is_active=True).order_by('-price').values_list('price', flat=True).first()
    return int(max_price) if max_price else 0


def _get_or_create_about_section():
    about = AboutSection.objects.order_by('pk').first()
    if about:
        return about
    return AboutSection.objects.create(
        title='Sobre mí',
        content='Cuenta aquí quién eres, tu estilo y cómo ayudas a tus clientes.',
        is_active=True,
    )


# ─────────────────────────────────────────────────────────────────────────────
# AUTH
# ─────────────────────────────────────────────────────────────────────────────
def login_view(request):
    if request.session.get('dashboard_logged_in'):
        return redirect('dashboard:index')

    form = LoginForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        username = form.cleaned_data.get('username')
        password = form.cleaned_data.get('password')
        if check_dashboard_credentials(username, password):
            request.session['dashboard_logged_in'] = True
            request.session['dashboard_username'] = username
            messages.success(request, f'¡Bienvenido, {username}!')
            return redirect('dashboard:index')
        messages.error(request, 'Credenciales incorrectas.')

    return render(request, 'dashboard/login.html', {'form': form})


def logout_view(request):
    request.session.pop('dashboard_logged_in', None)
    request.session.pop('dashboard_username', None)
    messages.info(request, 'Has cerrado la sesión del dashboard.')
    return redirect('dashboard:login')


# ─────────────────────────────────────────────────────────────────────────────
# INICIO
# ─────────────────────────────────────────────────────────────────────────────
@dashboard_auth_required
def index(request):
    posts = Post.objects.all().order_by('-created_at')
    servicios = Servicio.objects.all().order_by('order')
    cupones = Coupon.objects.all().order_by('-created_at')
    about = AboutSection.objects.order_by('pk').first()
    return render(request, 'dashboard/index.html', {
        'posts': posts,
        'servicios': servicios,
        'cupones': cupones,
        'about': about,
        'title': 'Panel de Administración',
    })


# ─────────────────────────────────────────────────────────────────────────────
# POSTS
# ─────────────────────────────────────────────────────────────────────────────
@dashboard_auth_required
def post_create(request):
    form = PostForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Post creado exitosamente.')
        return redirect('dashboard:index')

    return render(request, 'dashboard/post_form.html', {'form': form, 'action': 'Crear', 'title': 'Nuevo Post'})


@dashboard_auth_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk)
    form = PostForm(request.POST or None, request.FILES or None, instance=post)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Post actualizado correctamente.')
        return redirect('dashboard:index')

    return render(request, 'dashboard/post_form.html', {'form': form, 'action': 'Editar', 'title': 'Editar Post'})


@dashboard_auth_required
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        post.delete()
        messages.warning(request, f'Se eliminó el post "{post.title}".')
        return redirect('dashboard:index')

    return render(request, 'dashboard/confirm_delete.html', {
        'object': post,
        'object_name': post.title,
        'back_url': reverse('dashboard:index'),
    })


# ─────────────────────────────────────────────────────────────────────────────
# SERVICIOS
# ─────────────────────────────────────────────────────────────────────────────
@dashboard_auth_required
def servicio_create(request):
    form = ServicioForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Servicio creado exitosamente.')
        return redirect('dashboard:index')

    return render(request, 'dashboard/servicio_form.html', {'form': form, 'action': 'Crear', 'title': 'Nuevo Servicio'})


@dashboard_auth_required
def servicio_edit(request, pk):
    servicio = get_object_or_404(Servicio, pk=pk)
    form = ServicioForm(request.POST or None, request.FILES or None, instance=servicio)
    price_rules = servicio.price_rules.all().order_by('date_from')
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Servicio actualizado correctamente.')
        return redirect('dashboard:servicio_edit', pk=pk)

    return render(request, 'dashboard/servicio_form.html', {
        'form': form,
        'action': 'Editar',
        'title': f'Editar: {servicio.name}',
        'servicio': servicio,
        'price_rules': price_rules,
    })


@dashboard_auth_required
def servicio_delete(request, pk):
    servicio = get_object_or_404(Servicio, pk=pk)
    if request.method == 'POST':
        servicio.delete()
        messages.warning(request, f'Servicio "{servicio.name}" eliminado.')
        return redirect('dashboard:index')

    return render(request, 'dashboard/confirm_delete.html', {
        'object': servicio,
        'object_name': servicio.name,
        'back_url': reverse('dashboard:index'),
    })


# ─────────────────────────────────────────────────────────────────────────────
# REGLAS DE PRECIO POR FECHA
# ─────────────────────────────────────────────────────────────────────────────
@dashboard_auth_required
def precio_fecha_create(request, servicio_pk):
    servicio = get_object_or_404(Servicio, pk=servicio_pk)
    form = ServicioPrecioFechaForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        rule = form.save(commit=False)
        rule.servicio = servicio
        rule.save()
        messages.success(request, 'Regla de precio agregada.')
        return redirect('dashboard:servicio_edit', pk=servicio_pk)

    return render(request, 'dashboard/precio_fecha_form.html', {
        'form': form,
        'servicio': servicio,
        'title': f'Agregar precio por fecha — {servicio.name}',
    })


@dashboard_auth_required
def precio_fecha_delete(request, pk):
    rule = get_object_or_404(ServicioPrecioFecha, pk=pk)
    servicio_pk = rule.servicio.pk
    if request.method == 'POST':
        rule.delete()
        messages.warning(request, 'Regla de precio eliminada.')
        return redirect('dashboard:servicio_edit', pk=servicio_pk)

    return render(request, 'dashboard/confirm_delete.html', {
        'object': rule,
        'object_name': str(rule),
        'back_url': reverse('dashboard:servicio_edit', args=[servicio_pk]),
    })


# ─────────────────────────────────────────────────────────────────────────────
# CUPONES
# ─────────────────────────────────────────────────────────────────────────────
@dashboard_auth_required
def coupon_create(request):
    form = CouponForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        coupon = form.save(commit=False)
        coupon.code = coupon.code.upper()
        coupon.save()
        messages.success(request, f'Cupón "{coupon.code}" creado exitosamente.')
        return redirect('dashboard:index')

    return render(request, 'dashboard/coupon_form.html', {
        'form': form,
        'action': 'Crear',
        'title': 'Nuevo Cupón',
        'max_service_price': _get_max_service_price(),
    })


@dashboard_auth_required
def coupon_edit(request, pk):
    coupon = get_object_or_404(Coupon, pk=pk)
    form = CouponForm(request.POST or None, instance=coupon)
    if request.method == 'POST' and form.is_valid():
        edited_coupon = form.save(commit=False)
        edited_coupon.code = edited_coupon.code.upper()
        edited_coupon.save()
        messages.success(request, f'Cupón "{edited_coupon.code}" actualizado.')
        return redirect('dashboard:index')

    return render(request, 'dashboard/coupon_form.html', {
        'form': form,
        'action': 'Editar',
        'title': f'Editar Cupón: {coupon.code}',
        'max_service_price': _get_max_service_price(),
    })


@dashboard_auth_required
def coupon_delete(request, pk):
    coupon = get_object_or_404(Coupon, pk=pk)
    if request.method == 'POST':
        coupon.delete()
        messages.warning(request, f'Cupón "{coupon.code}" eliminado.')
        return redirect('dashboard:index')

    return render(request, 'dashboard/confirm_delete.html', {
        'object': coupon,
        'object_name': coupon.code,
        'back_url': reverse('dashboard:index'),
    })


# ─────────────────────────────────────────────────────────────────────────────
# SOBRE MI
# ─────────────────────────────────────────────────────────────────────────────
@dashboard_auth_required
def about_edit(request):
    about = _get_or_create_about_section()
    form = AboutSectionForm(request.POST or None, request.FILES or None, instance=about)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Sección "Sobre mí" actualizada correctamente.')
        return redirect('dashboard:about_edit')

    return render(request, 'dashboard/about_form.html', {
        'form': form,
        'about': about,
        'title': 'Editar sección Sobre mí',
    })
