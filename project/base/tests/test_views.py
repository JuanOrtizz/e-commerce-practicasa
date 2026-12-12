from decimal import Decimal

import pytest
from django.core import mail
from django.test.utils import override_settings
from django.urls import reverse

from base.models import ConsultaModel
from productos.models import CategoriaModel
from usuarios.models import UsuarioModel
from ventas.models import VentaModel

@pytest.mark.django_db
def test_index_status_200(client):
    response = client.get(reverse('index'))
    assert response.status_code == 200


@pytest.mark.django_db
def test_index_muestra_categorias(client):
    CategoriaModel.objects.create(nombre='Cocina', slug='cocina')
    response = client.get(reverse('index'))
    html = response.content.decode()
    assert 'Categorías' in html
    assert 'Cocina' in html


@pytest.mark.django_db
def test_index_oculta_secciones_sin_productos(client):
    response = client.get(reverse('index'))
    html = response.content.decode()
    assert '>Destacados<' not in html
    assert '>Ofertas<' not in html
    assert '>Última unidad<' not in html
    assert 'No hay productos' not in html
    assert 'No hay ofertas' not in html


@pytest.mark.django_db
def test_index_muestra_ver_todas_solo_con_mas_de_ocho_categorias(client):
    for indice in range(8):
        CategoriaModel.objects.create(
            nombre=f'Categoria {indice}', slug=f'categoria-{indice}'
        )
    response = client.get(reverse('index'))
    assert 'Ver todas las categorías' not in response.content.decode()

    CategoriaModel.objects.create(nombre='Categoria 9', slug='categoria-9')
    response = client.get(reverse('index'))
    assert 'Ver todas las categorías' in response.content.decode()


@pytest.mark.django_db
def test_index_muestra_panel_de_contacto(client):
    response = client.get(reverse('index'))
    html = response.content.decode()
    assert '¿Te ayudamos a elegir?' in html
    assert reverse('contacto') in html
    assert 'https://wa.me/' in html


@pytest.mark.django_db
def test_contacto_get_200(client):
    response = client.get(reverse('contacto'))
    assert response.status_code == 200


@pytest.mark.django_db
def test_flujo_contacto_invalido(client, invalid_consulta_data):
    response = client.post(reverse('contacto'), invalid_consulta_data)
    data = response.json()
    assert data['success'] is False
    assert 'errors' in data
    assert ConsultaModel.objects.count() == 0


@override_settings(EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend')
@pytest.mark.django_db
def test_flujo_contacto_valido(client, consulta_data):
    response = client.post(reverse('contacto'), consulta_data)
    data = response.json()
    assert data['success'] is True
    assert 'Recibimos tu consulta' in data['message']
    assert ConsultaModel.objects.count() == 1
    assert ConsultaModel.objects.first().estado == ConsultaModel.Estados.PENDIENTE
    assert len(mail.outbox) == 1
    assert 'Consulta en la web' in mail.outbox[0].subject

@override_settings(EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend')
@pytest.mark.django_db
def test_ratelimit_contacto_bloquea(client, consulta_data):
    from django.core.cache import cache
    cache.clear()

    for _ in range(5):
        response = client.post(reverse('contacto'), consulta_data)
        assert response.status_code == 200

    response = client.post(reverse('contacto'), consulta_data)
    assert response.status_code == 403


@pytest.mark.django_db
def test_faqs_status_200(client):
    response = client.get(reverse('faqs'))
    assert response.status_code == 200


@pytest.mark.django_db
def test_terminos_y_condiciones_status_200(client):
    response = client.get(reverse('terminos_y_condiciones'))
    assert response.status_code == 200
    content = response.content.decode()
    assert 'id="medios-de-pago"' in content
    assert 'id="pedidos-pendientes"' in content
    assert 'Última actualización' not in content


@pytest.mark.django_db
def test_politicas_de_privacidad_status_200(client):
    response = client.get(reverse('politicas_de_privacidad'))
    assert response.status_code == 200
    content = response.content.decode()
    assert 'id="cookies"' in content
    assert 'id="derechos"' in content
    assert 'Última actualización' not in content


@pytest.mark.django_db
def test_cambios_y_devoluciones_status_200(client):
    response = client.get(reverse('cambios_y_devoluciones'))
    assert response.status_code == 200
    content = response.content.decode()
    assert 'id="arrepentimiento"' in content
    assert '10 días corridos' in content
    assert 'Última actualización' not in content


@pytest.mark.django_db
def test_footer_enlaza_al_derecho_de_arrepentimiento(client):
    response = client.get(reverse('index'))
    assert response.status_code == 200
    assert '/derecho-de-arrepentimiento/' in response.content.decode()


@pytest.mark.django_db
def test_derecho_arrepentimiento_sin_sesion_redirige_a_legales(client):
    response = client.get(reverse('derecho_arrepentimiento'))
    assert response.status_code == 302
    assert response.url == f"{reverse('cambios_y_devoluciones')}#arrepentimiento"


def _crear_venta_para_usuario(usuario, estado):
    return VentaModel.objects.create(
        usuario=usuario,
        estado=estado,
        metodo_envio=VentaModel.MetodoEnvioChoices.RETIRO_LOCAL,
        metodo_pago=VentaModel.MetodoPagoChoices.EFECTIVO,
        nombre='Cliente Test',
        email='cliente@example.com',
        telefono='3434567890',
        subtotal=Decimal('1000'),
        total=Decimal('1000'),
    )


@pytest.mark.django_db
def test_derecho_arrepentimiento_sin_compras_confirmadas_redirige_a_legales(client):
    usuario = UsuarioModel.objects.create_user(
        email='cliente@example.com',
        nombre_completo='Cliente Test',
        password='TestPass123',
    )
    client.force_login(usuario)
    _crear_venta_para_usuario(usuario, VentaModel.EstadoChoices.PENDIENTE)

    response = client.get(reverse('derecho_arrepentimiento'))

    assert response.status_code == 302
    assert response.url == f"{reverse('cambios_y_devoluciones')}#arrepentimiento"


@pytest.mark.django_db
def test_derecho_arrepentimiento_con_compra_confirmada_redirige_a_mis_compras(client):
    usuario = UsuarioModel.objects.create_user(
        email='cliente@example.com',
        nombre_completo='Cliente Test',
        password='TestPass123',
    )
    client.force_login(usuario)
    _crear_venta_para_usuario(usuario, VentaModel.EstadoChoices.CONFIRMADA)

    response = client.get(reverse('derecho_arrepentimiento'))

    assert response.status_code == 302
    assert response.url == f"{reverse('mis_compras')}?destacar=arrepentimiento"


@pytest.mark.django_db
def test_nuestra_historia_status_200(client):
    response = client.get(reverse('nuestra_historia'))
    assert response.status_code == 200