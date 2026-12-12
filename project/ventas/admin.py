from django.contrib import admin

from .models import PagoModel, SolicitudArrepentimientoModel, VentaItemModel, VentaModel
from .services import eliminar_venta_service


class VentaItemInline(admin.TabularInline):
    model = VentaItemModel
    extra = 0
    readonly_fields = [
        'producto', 'cantidad', 'precio_unitario', 'precio_transferencia_unitario',
        'color_nombre', 'medida_nombre',
    ]


@admin.register(VentaModel)
class VentaAdmin(admin.ModelAdmin):
    list_display = ['id', 'nombre', 'estado', 'metodo_pago', 'metodo_envio', 'total', 'created_at']
    list_filter = ['estado', 'metodo_pago', 'metodo_envio']
    readonly_fields = [
        'usuario', 'nombre', 'email', 'telefono', 'direccion', 'numero', 'ciudad',
        'provincia', 'codigo_postal', 'notas', 'metodo_envio', 'metodo_pago',
        'subtotal', 'costo_envio', 'total', 'created_at',
    ]
    inlines = [VentaItemInline]

    def delete_model(self, request, obj):
        eliminar_venta_service(obj)
        super().delete_model(request, obj)

    def delete_queryset(self, request, queryset):
        for venta in queryset:
            eliminar_venta_service(venta)
        super().delete_queryset(request, queryset)


@admin.register(SolicitudArrepentimientoModel)
class SolicitudArrepentimientoAdmin(admin.ModelAdmin):
    list_display = ['codigo', 'venta', 'nombre', 'estado', 'fecha_recepcion', 'created_at']
    list_filter = ['estado', 'created_at']
    search_fields = ['codigo', 'nombre', 'email']
    readonly_fields = [
        'codigo', 'venta', 'usuario', 'nombre', 'email', 'telefono',
        'fecha_recepcion', 'motivo', 'created_at', 'updated_at',
    ]


@admin.register(PagoModel)
class PagoAdmin(admin.ModelAdmin):
    list_display = ['id', 'venta', 'estado', 'monto', 'payment_id', 'created_at']
    list_filter = ['estado']
    readonly_fields = [
        'venta', 'estado', 'payment_id', 'mp_preference_id', 'monto',
        'external_reference', 'created_at', 'updated_at',
    ]
