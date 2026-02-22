"""Etiquetas de plantilla para la app core."""
from django import template

register = template.Library()


@register.simple_tag(takes_context=True)
def site_name(context):
    """Devuelve el nombre del sitio de SiteConfiguration."""
    site = context.get('site')
    if site:
        return site.site_name
    return ''


@register.simple_tag(takes_context=True)
def whatsapp_link(context, message=''):
    """Generar un enlace directo de WhatsApp."""
    site = context.get('site')
    if site and site.whatsapp_number:
        number = site.whatsapp_number.replace('+', '').replace(' ', '')
        return f'https://wa.me/{number}?text={message}'
    return '#'


@register.filter
def currency_clp(value):
    """Formatea un número como peso chileno."""
    try:
        return f'${int(value):,}'.replace(',', '.')
    except (ValueError, TypeError):
        return value
