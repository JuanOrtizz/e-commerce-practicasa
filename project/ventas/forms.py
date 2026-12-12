import json
import re
from functools import lru_cache
from pathlib import Path
from django import forms
from django.conf import settings
from django.utils import timezone
from .models import SolicitudArrepentimientoModel, VentaModel

PATRON_UBICACION = re.compile(r"^[a-zA-Z0-9áéíóúüñÁÉÍÓÚÜÑ .,'°()/-]+$")
PATRON_LETRA = re.compile(r"[a-zA-ZáéíóúüñÁÉÍÓÚÜÑ]")

@lru_cache(maxsize=1)
def get_datos_localidades():
    ruta = Path(settings.BASE_DIR) / 'static' / 'data' / 'localidades_ar.json'
    try:
        with ruta.open(encoding='utf-8') as archivo:
            return json.load(archivo)
    except (OSError, ValueError):
        return {}

def get_localidades_por_provincia():
    return get_datos_localidades().get('localidades', {})

def get_provincias_argentina():
    return tuple(get_datos_localidades().get('provincias', ()))

class CheckoutForm(forms.Form):
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'id': 'id_email',
            'placeholder': '',
        }),
    )
    nombre = forms.CharField(
        label='Nombre completo',
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'id': 'id_nombre',
            'placeholder': '',
        }),
    )
    telefono = forms.CharField(
        label='Teléfono',
        max_length=25,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'id': 'id_telefono',
            'placeholder': '',
        }),
    )
    provincia = forms.CharField(
        label='Provincia',
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'id': 'id_provincia',
            'placeholder': '',
            'autocomplete': 'off',
            'data-autocompletar': 'provincia',
        }),
    )
    ciudad = forms.CharField(
        label='Ciudad',
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'id': 'id_ciudad',
            'placeholder': '',
            'autocomplete': 'off',
            'data-autocompletar': 'ciudad',
        }),
    )
    direccion = forms.CharField(
        label='Dirección',
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'id': 'id_direccion',
            'placeholder': '',
        }),
    )
    numero = forms.CharField(
        label='Número',
        max_length=6,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'id': 'id_numero',
            'placeholder': '',
        }),
    )
    codigo_postal = forms.CharField(
        label='CP',
        max_length=4,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'id': 'id_codigo_postal',
            'placeholder': '',
        }),
    )
    notas = forms.CharField(
        label='Notas o referencias (opcional)',
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'id': 'id_notas',
            'placeholder': '',
            'rows': '2',
        }),
    )

    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre', '').strip()
        if len(nombre) >= 2 and len(nombre) <= 150:
            if not re.fullmatch(r'^[a-zA-ZáéíóúñÁÉÍÓÚÑ]+(?:\s[a-zA-ZáéíóúñÁÉÍÓÚÑ]+)*$', nombre, re.IGNORECASE):
                raise forms.ValidationError("El nombre no es válido (solo letras y espacios).")
        else:
            raise forms.ValidationError("Nombre: de 2 a 150 caracteres")
        return nombre

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip()
        if len(email) >= 6 and len(email) <= 254:
            if not re.match(r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$', email, re.IGNORECASE):
                raise forms.ValidationError("El email no es válido.")
        else:
            raise forms.ValidationError("Email: de 6 a 254 caracteres.")
        return email

    def clean_telefono(self):
        telefono = self.cleaned_data.get('telefono', '').strip()
        if len(telefono) >= 6 and len(telefono) <= 25:
            if not re.fullmatch(r'^\+?[0-9\s-]{6,25}$', telefono):
                raise forms.ValidationError("El teléfono no es válido.")
        else:
            raise forms.ValidationError("Teléfono: de 6 a 25 caracteres.")
        return telefono

    def clean_direccion(self):
        direccion = self.cleaned_data.get('direccion', '').strip()
        if len(direccion) >= 2 and len(direccion) <= 100:
            if not re.fullmatch(r"^[a-zA-Z0-9áéíóúüñÁÉÍÓÚÜÑ .\-'º#]+$", direccion, re.IGNORECASE):
                raise forms.ValidationError("La dirección no es válida.")
        else:
            raise forms.ValidationError("Dirección: de 2 a 100 caracteres")
        return direccion

    def clean_numero(self):
        numero = self.cleaned_data.get('numero', '').strip()
        if len(numero) >= 1 and len(numero) <= 6:
            if not re.fullmatch(r'^\d+$', numero):
                raise forms.ValidationError("El número no es válido (solo dígitos).")
        else:
            raise forms.ValidationError("Número: de 1 a 6 dígitos.")
        return numero

    def clean_ciudad(self):
        ciudad = self.cleaned_data.get('ciudad', '').strip()
        if len(ciudad) < 2 or len(ciudad) > 100:
            raise forms.ValidationError("Ciudad: de 2 a 100 caracteres")
        if not PATRON_UBICACION.fullmatch(ciudad) or not PATRON_LETRA.search(ciudad):
            raise forms.ValidationError("La ciudad no es válida.")
        provincia = self.cleaned_data.get('provincia')
        localidades = get_localidades_por_provincia().get(provincia)
        if localidades is not None and ciudad not in localidades:
            raise forms.ValidationError(
                'Ciudad inválida. Seleccioná una opción válida.'
            )
        return ciudad

    def clean_provincia(self):
        provincia = self.cleaned_data.get('provincia', '').strip()
        if provincia not in get_provincias_argentina():
            raise forms.ValidationError(
                'Provincia inválida. Seleccioná una opción válida.'
            )
        return provincia

    def clean_codigo_postal(self):
        codigo_postal = self.cleaned_data.get('codigo_postal', '').strip()
        if len(codigo_postal) < 4:
            raise forms.ValidationError("El CP debe tener 4 dígitos.")
        if not re.fullmatch(r'[0-9]{4}', codigo_postal):
            raise forms.ValidationError("El CP debe tener solo números.")
        return codigo_postal


class EnvioForm(forms.Form):
    metodo_envio = forms.ChoiceField(
        choices=VentaModel.MetodoEnvioChoices.choices,
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'id': 'id_metodo_envio'}),
    )


class MetodoPagoForm(forms.Form):
    metodo_pago = forms.ChoiceField(
        choices=VentaModel.MetodoPagoChoices.choices,
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'id': 'id_metodo_pago'}),
    )


class ConfirmacionForm(forms.Form):
    acepto_terminos = forms.BooleanField(
        required=True,
        error_messages={
            'required': 'Tenés que aceptar los Términos y Condiciones y la Política de Privacidad para continuar.'
        },
        widget=forms.CheckboxInput(attrs={
            'class': 'form-check-input',
            'id': 'id_acepto_terminos',
        }),
    )


class VentaArrepentimientoChoiceField(forms.ModelChoiceField):
    def label_from_instance(self, obj):
        return f'Venta #{obj.id}'


class SolicitudArrepentimientoForm(forms.ModelForm):
    fecha_recepcion = forms.DateField(
        label='Fecha de recepción',
        input_formats=['%d/%m/%Y', '%Y-%m-%d'],
        error_messages={
            'required': 'Indicá la fecha de recepción.',
            'invalid': 'Ingresá una fecha válida.',
        },
        widget=forms.TextInput(attrs={
            'class': 'form-control calendario-input',
            'id': 'id_fecha_recepcion',
            'placeholder': 'dd/mm/aaaa',
            'autocomplete': 'off',
            'readonly': True,
            'data-calendario': 'arrepentimiento',
            'aria-haspopup': 'dialog',
        }),
    )

    declaracion = forms.BooleanField(
        required=True,
        error_messages={
            'required': 'Tenés que declarar que el producto está sin uso y conserva su embalaje original.'
        },
        widget=forms.CheckboxInput(attrs={
            'class': 'form-check-input',
            'id': 'id_declaracion',
        }),
    )

    class Meta:
        model = SolicitudArrepentimientoModel
        fields = ['venta', 'fecha_recepcion', 'motivo']
        field_classes = {'venta': VentaArrepentimientoChoiceField}
        widgets = {
            'venta': forms.Select(attrs={'class': 'form-select', 'id': 'id_venta'}),
            'motivo': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'id': 'id_motivo',
                'placeholder': 'Opcional',
            }),
        }

    def __init__(self, *args, usuario=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['venta'].queryset = (
            VentaModel.objects.filter(
                usuario=usuario,
                estado=VentaModel.EstadoChoices.CONFIRMADA,
            ).order_by('-created_at')
        )
        self.fields['venta'].empty_label = 'Seleccioná un pedido'
        self.fields['venta'].error_messages.update({
            'required': 'Seleccioná un pedido.',
            'invalid_choice': 'Seleccioná un pedido válido.',
        })

    def clean_fecha_recepcion(self):
        fecha = self.cleaned_data['fecha_recepcion']
        if fecha > timezone.localdate():
            raise forms.ValidationError('La fecha de recepción no puede ser futura.')
        return fecha


class VentaAdminForm(forms.ModelForm):
    class Meta:
        model = VentaModel
        fields = ['estado']
        widgets = {
            'estado': forms.Select(attrs={'class': 'form-select', 'id': 'id_estado'}),
        }
