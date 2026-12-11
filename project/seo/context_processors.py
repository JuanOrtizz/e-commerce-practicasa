import re

from django.conf import settings


def _telefono_intl(telefono):
    return '+' + re.sub(r'\D', '', telefono)


def seo_info(request):
    base_url = f'{request.scheme}://{request.get_host()}'
    datos_local = getattr(settings, 'DATOS_LOCAL', {})
    telefono = datos_local.get('whatsapp') or '+54 9 3435 46-8162'
    return {
        'canonical_url': f'{base_url}{request.path}',
        'SITE_URL': settings.SITE_URL,
        'SITE_NOMBRE': 'Practicasa',
        'SITE_EMPRESA': (
            'Practicasa, tienda online de artículos para el hogar con envíos '
            'a todo el país. Retiro local en Nogoyá, Entre Ríos.'
        ),
        'SITE_LOGO': f'{base_url}{settings.STATIC_URL}img/logo_practicasa.png',
        'SITE_TELEFONO': telefono,
        'SITE_TELEFONO_INTL': _telefono_intl(telefono),
        'SITE_EMAIL': getattr(settings, 'EMAIL_COMERCIO', ''),
        'SITE_DIRECCION': datos_local.get('direccion') or '',
        'SITE_CIUDAD': datos_local.get('ciudad') or '',
        'SITE_HORARIO': datos_local.get('horario') or '',
        'LEGAL_VERSION': getattr(settings, 'LEGAL_VERSION', '1.0'),
        'PEDIDO_TTL_HORAS': getattr(settings, 'PEDIDO_TTL_HORAS', 4),
        'MAX_PEDIDOS_PENDIENTES': getattr(settings, 'MAX_PEDIDOS_PENDIENTES', 2),
        'SITE_REDES': {
            'tiktok': 'https://www.tiktok.com/@practicasa.arg',
            'facebook': 'https://www.facebook.com/practicasa.nogoya#',
            'instagram': 'https://www.instagram.com/practicasa.nogoya',
        },
        'es_noindex': getattr(request, 'es_noindex', False),
    }