import pytest
from django.core import mail
from django.test.utils import override_settings
from project.services import LOGO_EMAIL_CID, enviar_email, get_email_logo_url
from base.services import (
    obtener_categorias,
    obtener_productos_destacados,
    obtener_productos_en_oferta,
)
from productos.models import CategoriaModel, SubcategoriaModel, ProductoModel


@override_settings(EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend')
def test_enviar_email_exitoso():
    result = enviar_email(
        asunto='Test',
        mensaje_texto='Texto plano',
        mensaje_html='<p>HTML</p>',
        destinatarios=['test@example.com'],
    )
    assert result is True
    assert len(mail.outbox) == 1
    assert mail.outbox[0].subject == 'Test'
    assert mail.outbox[0].to == ['test@example.com']


@override_settings(EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend')
def test_enviar_email_multiples_destinatarios():
    result = enviar_email('Test', 'Texto', '<p>HTML</p>', ['a@x.com', 'b@x.com'])
    assert result is True
    assert len(mail.outbox) == 1
    assert len(mail.outbox[0].to) == 2


@override_settings(EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend')
def test_enviar_email_incluye_html():
    result = enviar_email('Test', 'Texto', '<p>HTML</p>', ['test@example.com'])
    assert result is True
    assert mail.outbox[0].message().is_multipart()


@override_settings(EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend')
def test_enviar_email_incluye_logo_inline():
    result = enviar_email('Test', 'Texto', '<p>HTML</p>', ['test@example.com'])
    assert result is True
    imagenes = [
        parte for parte in mail.outbox[0].message().walk()
        if parte.get_content_type() == 'image/png'
    ]
    assert len(imagenes) == 1
    assert imagenes[0].get('Content-ID') == f'<{LOGO_EMAIL_CID}>'


@override_settings(SITE_URL='https://practicasashop.com.ar')
def test_get_email_logo_url_usa_site_url():
    assert get_email_logo_url() == (
        'https://practicasashop.com.ar/static/img/logo_practicasa.png'
    )


@pytest.mark.django_db
def test_obtener_categorias_devuelve_todas_ordenadas():
    CategoriaModel.objects.create(nombre='Zapatería', slug='zapateria')
    CategoriaModel.objects.create(nombre='Baño', slug='bano')

    categorias = obtener_categorias()

    assert [c.nombre for c in categorias] == ['Baño', 'Zapatería']


@pytest.mark.django_db
def test_producto_puede_aparecer_en_varias_secciones():
    categoria = CategoriaModel.objects.create(nombre='Ropa', slug='ropa')
    subcategoria = SubcategoriaModel.objects.create(
        categoria=categoria, nombre='Camisetas', slug='camisetas'
    )
    producto = ProductoModel.objects.create(
        subcategoria=subcategoria,
        nombre='Remera',
        descripcion='Test',
        slug='remera',
        sku='SKU-001',
        precio=100,
        precio_transferencia=90,
        stock=5,
        destacado=True,
        promocion='10%',
    )

    destacados = obtener_productos_destacados()
    oferta = obtener_productos_en_oferta()

    assert producto in destacados
    assert producto in oferta
