import json
import re

import pytest
from django.test import override_settings

from seo.context_processors import _mapa_link
from seo.templatetags.seo_tags import absolute_url


def test_mapa_link_convierte_embed_en_enlace_de_direcciones():
    url = _mapa_link({
        'mapa_url': 'https://www.google.com/maps/embed/v1/place?key=abc&q=Practicasa+Nogoya',
    })
    assert url == (
        'https://www.google.com/maps/dir/?api=1&destination=Practicasa+Nogoya'
    )


def test_mapa_link_usa_direccion_si_no_hay_url():
    url = _mapa_link({
        'direccion': 'San Martin 123',
        'ciudad': 'Nogoyá',
        'nombre': 'Practicasa',
    })
    assert url.startswith('https://www.google.com/maps/dir/?api=1&destination=')


def test_absolute_url_no_duplica_dominio_en_url_absoluta():
    assert absolute_url(
        'https://cdn.practicasashop.com.ar/productos/x.webp',
        'https://practicasashop.com.ar',
    ) == 'https://cdn.practicasashop.com.ar/productos/x.webp'


def test_absolute_url_prefija_site_url_en_ruta_relativa():
    assert absolute_url(
        '/media/productos/x.webp', 'https://practicasashop.com.ar/'
    ) == 'https://practicasashop.com.ar/media/productos/x.webp'


def test_absolute_url_devuelve_vacio_si_no_hay_url():
    assert absolute_url('', 'https://practicasashop.com.ar') == ''


@pytest.mark.django_db
def test_robots_txt(client):
    response = client.get('/robots.txt')
    assert response.status_code == 200
    assert response['Content-Type'].startswith('text/plain')
    assert 'Sitemap:' in response.content.decode()


@pytest.mark.django_db
def test_llms_txt(client):
    response = client.get('/llms.txt')
    assert response.status_code == 200
    assert response['Content-Type'].startswith('text/plain')
    assert 'Practicasa' in response.content.decode()
    assert 'instagram.com/practicasa.nogoya' in response.content.decode()


@override_settings(DATOS_LOCAL={
    'nombre': 'Practicasa',
    'ciudad': 'Nogoyá, Entre Ríos',
    'direccion': 'San Martín 123',
    'horario': 'Lunes a sábado de 9 a 13',
    'whatsapp': '+5493435468162',
    'mapa_url': '',
})
@pytest.mark.django_db
def test_llms_txt_incluye_datos_del_local(client):
    content = client.get('/llms.txt').content.decode()
    assert 'Dirección: San Martín 123, Nogoyá, Entre Ríos' in content
    assert 'Horario: Lunes a sábado de 9 a 13' in content
    assert 'instagram.com/practicasa.nogoya' in content
    assert 'tiktok.com/@practicasa.arg' in content
    assert 'facebook.com/practicasa.nogoya' in content


@pytest.mark.django_db
def test_sitemap_xml(client):
    response = client.get('/sitemap.xml')
    assert response.status_code == 200
    assert '<urlset' in response.content.decode()


@pytest.mark.django_db
def test_paginas_publicas_sin_noindex(client):
    for url in ['/', '/faqs/', '/contacto/']:
        response = client.get(url)
        assert response.status_code == 200
        assert 'X-Robots-Tag' not in response


@pytest.mark.django_db
def test_paginas_internas_con_noindex(client):
    for url in ['/carrito/', '/usuarios/login/', '/productos/search/']:
        response = client.get(url)
        assert response['X-Robots-Tag'] == 'noindex'


@pytest.mark.django_db
def test_paginas_internas_con_meta_noindex(client):
    for url in ['/usuarios/login/', '/productos/search/']:
        response = client.get(url)
        content = response.content.decode()
        assert '<meta name="robots" content="noindex, nofollow">' in content


@pytest.mark.django_db
def test_home_json_ld_store(client):
    response = client.get('/')
    content = response.content.decode()
    assert '"@type": "Store"' in content
    assert 'https://schema.org' in content
    assert '+5493435468162' in content


@override_settings(DATOS_LOCAL={
    'nombre': 'Practicasa',
    'ciudad': 'Nogoyá, Entre Ríos',
    'direccion': 'San Martín 123',
    'horario': 'Lunes a sábado de 9 a 13',
    'whatsapp': '+5493435468162',
    'mapa_url': 'https://maps.google.com/?q=Practicasa',
})
@pytest.mark.django_db
def test_home_json_ld_store_usa_datos_del_local(client):
    content = client.get('/').content.decode()
    assert 'San Martín 123' in content
    assert 'Lunes a sábado de 9 a 13' in content
    bloques = [
        json.loads(bloque)
        for bloque in re.findall(
            r'<script type="application/ld\+json">(.*?)</script>', content, re.S
        )
    ]
    store = next(bloque for bloque in bloques if bloque.get('@type') == 'Store')
    assert store['address']['streetAddress'] == 'San Martín 123'
    assert store['openingHours'] == 'Lunes a sábado de 9 a 13'
    assert store['hasMap'] == 'https://maps.google.com/?q=Practicasa'


@pytest.mark.django_db
def test_home_json_ld_es_json_valido(client):
    content = client.get('/').content.decode()
    bloques = re.findall(
        r'<script type="application/ld\+json">(.*?)</script>', content, re.S
    )
    assert bloques
    for bloque in bloques:
        json.loads(bloque)
