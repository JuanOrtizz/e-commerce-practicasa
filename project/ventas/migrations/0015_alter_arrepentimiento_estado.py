from django.db import migrations, models


def convertir_resueltas(apps, schema_editor):
    Solicitud = apps.get_model('ventas', 'SolicitudArrepentimientoModel')
    Solicitud.objects.filter(estado='resuelta').update(estado='devuelto')


class Migration(migrations.Migration):

    dependencies = [
        ('ventas', '0014_solicitudarrepentimientomodel'),
    ]

    operations = [
        migrations.AlterField(
            model_name='solicitudarrepentimientomodel',
            name='estado',
            field=models.CharField(choices=[('pendiente', 'Pendiente'), ('devuelto', 'Devuelto'), ('cancelado', 'Cancelado')], default='pendiente', max_length=20),
        ),
        migrations.RunPython(convertir_resueltas, migrations.RunPython.noop),
    ]
