from decimal import Decimal

from django.conf import settings
from django.db import models


class VentaModel(models.Model):
    class EstadoChoices(models.TextChoices):
        PENDIENTE = 'pendiente', 'Pendiente'
        CONFIRMADA = 'confirmada', 'Confirmada'
        CANCELADA = 'cancelada', 'Cancelada'

    class MetodoEnvioChoices(models.TextChoices):
        RETIRO_LOCAL = 'retiro_local', 'Retiro en el local'
        ENVIO_DOMICILIO = 'envio_domicilio', 'Envío a domicilio'
        COORDINAR_ENTREGA = 'coordinar_entrega', 'Coordinar entrega'

    class MetodoPagoChoices(models.TextChoices):
        EFECTIVO = 'efectivo', 'Efectivo (local)'
        TRANSFERENCIA = 'transferencia', 'Transferencia'
        MERCADO_PAGO = 'mercado_pago', 'Mercado Pago'

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='ventas'
    )
    estado = models.CharField(
        max_length=20, choices=EstadoChoices.choices, default=EstadoChoices.PENDIENTE
    )
    metodo_envio = models.CharField(
        max_length=20, choices=MetodoEnvioChoices.choices
    )
    metodo_pago = models.CharField(
        max_length=20, choices=MetodoPagoChoices.choices
    )
    nombre = models.CharField(max_length=150)
    email = models.EmailField()
    telefono = models.CharField(max_length=20)
    direccion = models.CharField(max_length=255, null=True, blank=True)
    numero = models.CharField(max_length=10, null=True, blank=True)
    ciudad = models.CharField(max_length=100, null=True, blank=True)
    provincia = models.CharField(max_length=100, null=True, blank=True)
    codigo_postal = models.CharField(max_length=10, null=True, blank=True)
    notas = models.TextField(null=True, blank=True)
    acepto_terminos = models.BooleanField(default=False)
    fecha_aceptacion = models.DateTimeField(null=True, blank=True)
    version_legal = models.CharField(max_length=20, blank=True)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    costo_envio = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'ventas'
        verbose_name = 'Venta'
        verbose_name_plural = 'Ventas'
        ordering = ['-created_at']

    def __str__(self):
        return f'Venta {self.id} de {self.nombre}'

    @property
    def subtotal_transferencia(self):
        return sum((item.subtotal_transferencia for item in self.items.all()), Decimal('0'))

    @property
    def total_transferencia(self):
        return self.subtotal_transferencia + self.costo_envio

    @property
    def tiene_pagos_duplicados(self):
        return (
            self.pagos.filter(estado=PagoModel.EstadoChoices.APROBADO).count() > 1
        )


class SolicitudArrepentimientoModel(models.Model):
    class EstadoChoices(models.TextChoices):
        PENDIENTE = 'pendiente', 'Pendiente'
        DEVUELTO = 'devuelto', 'Devuelto'
        CANCELADO = 'cancelado', 'Cancelado'

    codigo = models.CharField(max_length=20, unique=True, db_index=True)
    venta = models.ForeignKey(
        VentaModel, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='arrepentimientos'
    )
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
        related_name='arrepentimientos'
    )
    nombre = models.CharField(max_length=150)
    email = models.EmailField()
    telefono = models.CharField(max_length=20)
    fecha_recepcion = models.DateField()
    motivo = models.TextField(blank=True)
    estado = models.CharField(
        max_length=20, choices=EstadoChoices.choices, default=EstadoChoices.PENDIENTE
    )
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'ventas_arrepentimientos'
        verbose_name = 'Solicitud de arrepentimiento'
        verbose_name_plural = 'Solicitudes de arrepentimiento'
        ordering = ['-created_at']
        constraints = [
            models.UniqueConstraint(
                fields=['venta'],
                condition=models.Q(estado='pendiente'),
                name='unique_arrepentimiento_pendiente_por_venta',
            ),
        ]

    def __str__(self):
        return f'{self.codigo} - Venta {self.venta_id}'


class PagoModel(models.Model):
    class EstadoChoices(models.TextChoices):
        PENDIENTE = 'pendiente', 'Pendiente'
        APROBADO = 'aprobado', 'Aprobado'
        RECHAZADO = 'rechazado', 'Rechazado'
        VENCIDO = 'vencido', 'Vencido'
        CANCELADO = 'cancelado', 'Cancelado'
        REEMBOLSADO = 'reembolsado', 'Reembolsado'

    venta = models.ForeignKey(
        VentaModel, on_delete=models.CASCADE, related_name='pagos'
    )
    estado = models.CharField(
        max_length=20, choices=EstadoChoices.choices, default=EstadoChoices.PENDIENTE
    )
    payment_id = models.CharField(
        max_length=40, unique=True, null=True, blank=True
    )
    mp_preference_id = models.CharField(max_length=100, null=True, blank=True)
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    external_reference = models.CharField(max_length=20, null=True, blank=True)
    metodo_pago_mp = models.CharField(max_length=50, null=True, blank=True)
    cuotas = models.PositiveIntegerField(null=True, blank=True)
    monto_cuota = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True
    )
    total_pagado = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True
    )
    tarjeta_ultimos_digitos = models.CharField(max_length=4, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'ventas_pagos'
        verbose_name = 'Pago'
        verbose_name_plural = 'Pagos'
        ordering = ['-created_at']

    @property
    def interes(self):
        if self.total_pagado is None:
            return None
        return self.total_pagado - self.monto

    def __str__(self):
        return f'Pago {self.payment_id or self.id} de la venta {self.venta_id}'


class VentaItemModel(models.Model):
    venta = models.ForeignKey(
        VentaModel, on_delete=models.CASCADE, related_name='items'
    )
    producto = models.ForeignKey(
        'productos.ProductoModel', on_delete=models.PROTECT
    )
    nombre_producto = models.CharField(max_length=150, null=True, blank=True)
    promocion = models.CharField(max_length=20, null=True, blank=True)
    cantidad = models.PositiveIntegerField(default=1)
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    precio_transferencia_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    precio_original_unitario = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True
    )
    precio_transferencia_original_unitario = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True
    )
    color_nombre = models.CharField(max_length=50, null=True, blank=True)
    color_hex = models.CharField(max_length=7, null=True, blank=True)
    medida_nombre = models.CharField(max_length=50, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'ventas_items'
        verbose_name = 'Item de la venta'
        verbose_name_plural = 'Items de la venta'

    def __str__(self):
        return f'{self.cantidad} x {self.producto.nombre}'

    @property
    def cantidad_paga(self):
        if self.promocion == '2x1':
            return (self.cantidad // 2) + (self.cantidad % 2)
        if self.promocion == '3x2':
            return ((self.cantidad // 3) * 2) + (self.cantidad % 3)
        return self.cantidad

    @property
    def subtotal(self):
        return self.precio_unitario * self.cantidad_paga

    @property
    def subtotal_transferencia(self):
        return self.precio_transferencia_unitario * self.cantidad_paga

    @property
    def tiene_promocion_porcentaje(self):
        return bool(self.promocion) and self.promocion in ('5%', '10%', '20%', '25%', '30%')

    @property
    def etiqueta_promocion(self):
        if not self.promocion:
            return None
        if self.tiene_promocion_porcentaje:
            return f'{self.promocion} OFF'
        return self.promocion
