from decimal import Decimal
from datetime import timedelta
import os
import uuid
from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils.text import slugify
from django.utils import timezone


def generar_slug_unico(nombre, modelo, max_length, pk=None):
    base = slugify(nombre)[:max_length] or 'item'
    slug = base
    contador = 2
    qs = modelo.objects.all()
    if pk:
        qs = qs.exclude(pk=pk)
    while qs.filter(slug=slug).exists():
        sufijo = f'-{contador}'
        slug = f'{base[:max_length - len(sufijo)]}{sufijo}'
        contador += 1
    return slug


def ruta_imagen_producto(instance, filename):
    extension = os.path.splitext(filename)[1].lower() or '.webp'
    return f'productos/{uuid.uuid4().hex}{extension}'


class CategoriaModel(models.Model):
    nombre = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)

    class Meta:
        db_table = 'categorias'
        verbose_name = 'Categoría'
        verbose_name_plural = 'Categorías'
        ordering = ['nombre']

    def __str__(self):
        return self.nombre

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = generar_slug_unico(
                self.nombre, CategoriaModel, self._meta.get_field('slug').max_length, self.pk
            )
        super().save(*args, **kwargs)


class SubcategoriaModel(models.Model):
    categoria = models.ForeignKey(
        CategoriaModel, on_delete=models.CASCADE, related_name='subcategorias'
    )
    nombre = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)

    class Meta:
        db_table = 'subcategorias'
        verbose_name = 'Subcategoría'
        verbose_name_plural = 'Subcategorías'
        ordering = ['nombre']

    def __str__(self):
        return f'{self.nombre} ({self.categoria.nombre})'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = generar_slug_unico(
                self.nombre, SubcategoriaModel, self._meta.get_field('slug').max_length, self.pk
            )
        super().save(*args, **kwargs)


class ColorModel(models.Model):
    nombre = models.CharField(max_length=50)
    codigo_hex = models.CharField(max_length=7, help_text='Ej: #FF0000')

    class Meta:
        db_table = 'colores'
        verbose_name = 'Color'
        verbose_name_plural = 'Colores'
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class MedidaModel(models.Model):
    nombre = models.CharField(max_length=50)

    class Meta:
        db_table = 'medidas'
        verbose_name = 'Medida'
        verbose_name_plural = 'Medidas'
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class TagModel(models.Model):
    class TagChoices(models.TextChoices):
        ULTIMA_UNIDAD = 'ultima_unidad', 'Última unidad'
        NUEVO = 'nuevo', 'Nuevo'
        OFERTA = 'oferta', 'Oferta'
        SIN_STOCK = 'sin_stock', 'Sin Stock'
        DESTACADO = 'destacado', 'Destacado'

    nombre = models.CharField(
        max_length=30, choices=TagChoices.choices, unique=True
    )

    class Meta:
        db_table = 'tags'
        verbose_name = 'Etiqueta'
        verbose_name_plural = 'Etiquetas'

    def __str__(self):
        return self.get_nombre_display()


class ProductoModel(models.Model):
    class PromocionChoices(models.TextChoices):
        DOS_POR_UNO = '2x1', '2x1'
        TRES_POR_DOS = '3x2', '3x2'
        CINCO = '5%', '5%'
        DIEZ = '10%', '10%'
        VEINTE = '20%', '20%'
        VEINTICINCO = '25%', '25%'
        TREINTA = '30%', '30%'

    subcategoria = models.ForeignKey(
        SubcategoriaModel, on_delete=models.CASCADE, related_name='productos'
    )
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    slug = models.SlugField(max_length=200, unique=True)
    sku = models.CharField(max_length=50, unique=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    precio_transferencia = models.DecimalField(
        max_digits=10, decimal_places=2,
        help_text='Precio con descuento por transferencia bancaria'
    )
    precio_final = models.DecimalField(
        max_digits=10, decimal_places=2, default=0,
        help_text='Precio final con promoción aplicada (para API y checkout)'
    )
    precio_transferencia_final = models.DecimalField(
        max_digits=10, decimal_places=2, default=0,
        help_text='Precio transferencia final con promoción aplicada (para filtros y display)'
    )
    stock = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(1000)]
    )
    peso = models.DecimalField(
        max_digits=6, decimal_places=2, null=True, blank=True,
        help_text='Peso en kg'
    )
    colores = models.ManyToManyField(ColorModel, blank=True)
    medidas = models.ManyToManyField(MedidaModel, blank=True)
    promocion = models.CharField(
        max_length=5, choices=PromocionChoices.choices,
        null=True, blank=True
    )
    tags = models.ManyToManyField(TagModel, blank=True)
    destacado = models.BooleanField(default=False)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'productos'
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'
        ordering = ['-created_at']

    def __str__(self):
        return self.nombre

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = generar_slug_unico(
                self.nombre, ProductoModel, self._meta.get_field('slug').max_length, self.pk
            )
        self._quitar_promocion_sin_stock()
        self._calcular_precios_finales()
        super().save(*args, **kwargs)
        self._asignar_tags_automaticos()

    def stock_minimo_para_promocion(self, promocion=None):
        if promocion is None:
            promocion = self.promocion
        if promocion == self.PromocionChoices.DOS_POR_UNO:
            return 2
        if promocion == self.PromocionChoices.TRES_POR_DOS:
            return 3
        return None

    def _quitar_promocion_sin_stock(self):
        stock_minimo = self.stock_minimo_para_promocion()
        if stock_minimo is not None and self.stock < stock_minimo:
            self.promocion = None

    def _calcular_precios_finales(self):
        if self.tiene_promocion_porcentaje and self.precio:
            desc = (Decimal('100') - self.porcentaje_descuento) / Decimal('100')
            self.precio_final = (self.precio * desc).quantize(Decimal('0.01'))
            self.precio_transferencia_final = (self.precio_transferencia * desc).quantize(Decimal('0.01'))
        else:
            self.precio_final = self.precio
            self.precio_transferencia_final = self.precio_transferencia

    def _asignar_tags_automaticos(self):
        tags = set()

        if self.stock == 0:
            tags.add(TagModel.TagChoices.SIN_STOCK)
        else:
            if self.destacado:
                tags.add(TagModel.TagChoices.DESTACADO)

            if self.stock == 1:
                tags.add(TagModel.TagChoices.ULTIMA_UNIDAD)

            if self.promocion:
                tags.add(TagModel.TagChoices.OFERTA)

            if self.created_at and self.created_at >= timezone.now() - timedelta(days=settings.DIAS_TAG_NUEVO):
                tags.add(TagModel.TagChoices.NUEVO)

        self.tags.set(TagModel.objects.filter(nombre__in=tags))

    @property
    def primera_imagen_valida(self):
        primera = self.imagenes.first()
        if primera and primera.imagen and primera.imagen.name:
            return primera
        return None

    @property
    def tiene_promocion_porcentaje(self):
        return self.promocion in ('5%', '10%', '20%', '25%', '30%')

    @property
    def porcentaje_descuento(self):
        return Decimal(self.promocion.replace('%', '')) if self.tiene_promocion_porcentaje else Decimal('0')

class ProductoImagenModel(models.Model):
    producto = models.ForeignKey(
        ProductoModel, on_delete=models.CASCADE, related_name='imagenes'
    )
    imagen = models.ImageField(upload_to=ruta_imagen_producto)
    orden = models.IntegerField(default=0)

    class Meta:
        db_table = 'productos_imagenes'
        verbose_name = 'Imagen del producto'
        verbose_name_plural = 'Imágenes del producto'
        ordering = ['orden']

    def __str__(self):
        return f'{self.producto.nombre} - Imagen {self.orden}'