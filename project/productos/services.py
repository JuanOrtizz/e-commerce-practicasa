import math

from django.db.models import Case, IntegerField, Max, Min, Value, When
from django.shortcuts import get_object_or_404
from .models import ProductoModel, CategoriaModel, SubcategoriaModel, ColorModel, MedidaModel, TagModel

def get_productos_activos():
    return ProductoModel.objects.filter(activo=True).select_related(
        'subcategoria__categoria'
    ).prefetch_related('imagenes', 'colores', 'medidas', 'tags')


def actualizar_tags_stock_service(producto_ids):
    for producto in ProductoModel.objects.filter(id__in=producto_ids):
        producto._asignar_tags_automaticos()

def aplicar_filtros(request, productos):
    categoria = request.GET.get('categoria')
    subcategoria = request.GET.get('subcategoria')
    colores = request.GET.getlist('color')
    medidas = request.GET.getlist('medida')
    promocion = request.GET.get('promocion')
    tags = request.GET.getlist('tag')
    precio_min = request.GET.get('precio_min')
    precio_max = request.GET.get('precio_max')
    orden = request.GET.get('orden', '-created_at')

    if categoria:
        productos = productos.filter(subcategoria__categoria__slug=categoria)
    if subcategoria:
        productos = productos.filter(subcategoria__slug=subcategoria)
    if colores:
        productos = productos.filter(colores__id__in=colores)
    if medidas:
        productos = productos.filter(medidas__id__in=medidas)
    if promocion:
        productos = productos.filter(promocion=promocion)
    if tags:
        productos = productos.filter(tags__nombre__in=tags)
    if precio_min:
        productos = productos.filter(precio_transferencia_final__gte=precio_min)
    if precio_max:
        productos = productos.filter(precio_transferencia_final__lte=precio_max)

    productos = productos.annotate(
        sin_stock=Case(
            When(stock=0, then=Value(1)),
            default=Value(0),
            output_field=IntegerField(),
        )
    )

    ordenes_validos = [
        'precio_transferencia_final', '-precio_transferencia_final',
        'nombre', '-nombre', 'created_at', '-created_at'
    ]
    if orden in ordenes_validos:
        productos = productos.order_by('sin_stock', orden)
    else:
        productos = productos.order_by('sin_stock', '-created_at')

    return productos.distinct()


def _precio_clampeado(valor, minimo, maximo, default):
    try:
        numero = int(float(valor))
    except (TypeError, ValueError):
        return default
    return min(max(numero, minimo), maximo)


def get_rango_precios_service(request):
    productos = get_productos_activos()
    categoria = request.GET.get('categoria')
    subcategoria = request.GET.get('subcategoria')
    if categoria:
        productos = productos.filter(subcategoria__categoria__slug=categoria)
    if subcategoria:
        productos = productos.filter(subcategoria__slug=subcategoria)

    rango = productos.aggregate(
        minimo=Min('precio_transferencia_final'),
        maximo=Max('precio_transferencia_final'),
    )
    if rango['minimo'] is None:
        return {
            'min': 0, 'max': 0, 'paso': 1,
            'actual_min': 0, 'actual_max': 0,
            'oculto_min': '', 'oculto_max': '',
            'deshabilitado': True,
        }

    minimo = int(math.floor(rango['minimo']))
    maximo = int(math.ceil(rango['maximo']))
    if minimo > maximo:
        minimo, maximo = maximo, minimo

    if maximo <= minimo:
        return {
            'min': minimo, 'max': minimo, 'paso': 1,
            'actual_min': minimo, 'actual_max': minimo,
            'oculto_min': '', 'oculto_max': '',
            'deshabilitado': True,
        }

    paso = max(1, round((maximo - minimo) / 100))
    maximo = minimo + paso * math.ceil((maximo - minimo) / paso)

    actual_min = _precio_clampeado(
        request.GET.get('precio_min'), minimo, maximo, minimo
    )
    actual_max = _precio_clampeado(
        request.GET.get('precio_max'), minimo, maximo, maximo
    )
    if actual_min > actual_max:
        actual_min, actual_max = actual_max, actual_min

    return {
        'min': minimo,
        'max': maximo,
        'paso': paso,
        'actual_min': actual_min,
        'actual_max': actual_max,
        'oculto_min': '' if actual_min <= minimo else actual_min,
        'oculto_max': '' if actual_max >= maximo else actual_max,
        'deshabilitado': False,
    }


def get_contexto_filtros(request, productos_filtrados=None):
    if productos_filtrados is None:
        productos_filtrados = get_productos_activos()

    categoria_slug = request.GET.get('categoria')
    subcategorias_qs = SubcategoriaModel.objects.none()
    if categoria_slug:
        subcategorias_qs = SubcategoriaModel.objects.filter(
            categoria__slug=categoria_slug
        )

    return {
        'todas_categorias': CategoriaModel.objects.prefetch_related('subcategorias').all(),
        'subcategorias_disponibles': subcategorias_qs,
        'todos_colores': ColorModel.objects.all(),
        'todas_medidas': MedidaModel.objects.all(),
        'tags_disponibles': TagModel.objects.all(),
    }


def get_producto_por_slug(categoria_slug, subcategoria_slug, slug):
    return get_object_or_404(
        ProductoModel,
        slug=slug,
        subcategoria__slug=subcategoria_slug,
        subcategoria__categoria__slug=categoria_slug,
        activo=True
    )
