from django.db.models.signals import post_delete
from django.dispatch import receiver

from productos.models import ProductoImagenModel


@receiver(post_delete, sender=ProductoImagenModel)
def auto_delete_imagen_on_delete(sender, instance, **kwargs):
    if instance.imagen and instance.imagen.name:
        instance.imagen.delete(save=False)
