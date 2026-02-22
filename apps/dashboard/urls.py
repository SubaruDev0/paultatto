from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    # Auth
    path('', views.index, name='index'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Posts
    path('posts/create/', views.post_create, name='post_create'),
    path('posts/edit/<int:pk>/', views.post_edit, name='post_edit'),
    path('posts/delete/<int:pk>/', views.post_delete, name='post_delete'),

    # Servicios
    path('servicios/crear/', views.servicio_create, name='servicio_create'),
    path('servicios/editar/<int:pk>/', views.servicio_edit, name='servicio_edit'),
    path('servicios/eliminar/<int:pk>/', views.servicio_delete, name='servicio_delete'),

    # Reglas de precio por fecha
    path('servicios/<int:servicio_pk>/precios/crear/', views.precio_fecha_create, name='precio_fecha_create'),
    path('servicios/precios/eliminar/<int:pk>/', views.precio_fecha_delete, name='precio_fecha_delete'),

    # Cupones
    path('cupones/crear/', views.coupon_create, name='coupon_create'),
    path('cupones/editar/<int:pk>/', views.coupon_edit, name='coupon_edit'),
    path('cupones/eliminar/<int:pk>/', views.coupon_delete, name='coupon_delete'),

    # Sobre mí
    path('sobre-mi/', views.about_edit, name='about_edit'),
]
