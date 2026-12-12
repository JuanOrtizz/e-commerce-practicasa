from django.urls import path

from . import views

urlpatterns = [
    path('checkout/', views.checkout, name='checkout'),
    path('envio/', views.envio, name='envio'),
    path('metodo-pago/', views.metodo_pago, name='metodo_pago'),
    path('confirmacion/', views.confirmacion, name='confirmacion'),
    path('pago-local/<int:venta_id>/', views.pago_local, name='pago_local'),
    path('pago/<int:venta_id>/', views.pago, name='pago'),
    path('mp-webhook/', views.mp_webhook, name='mp_webhook'),
    path('mis-compras/', views.mis_compras, name='mis_compras'),
    path('mis-compras/arrepentimiento/', views.solicitud_arrepentimiento, name='solicitud_arrepentimiento'),
]
