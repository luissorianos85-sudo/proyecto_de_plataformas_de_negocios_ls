from django import forms
from .models import Cotizacion, Vehiculo
from decimal import Decimal


class CotizacionForm(forms.ModelForm):
    class Meta:
        model = Cotizacion
        fields = ['vehiculo', 'cliente_nombre', 'vendedor_nombre', 'precio_negociado']
        widgets = {
            'vehiculo': forms.Select(attrs={'class': 'form-select'}),
            'cliente_nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del Cliente'}),
            'vendedor_nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del Vendedor'}),
            'precio_negociado': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if not self.instance.pk:
            self.fields['vehiculo'].queryset = Vehiculo.objects.filter(estado='DISPONIBLE')
        else:
            from django.db import models
            self.fields['vehiculo'].queryset = Vehiculo.objects.filter(
                models.Q(estado='DISPONIBLE') | models.Q(pk=self.instance.vehiculo.pk)
            )

    def clean(self):
        cleaned_data = super().clean()
        vehiculo = cleaned_data.get('vehiculo')
        precio_negociado = cleaned_data.get('precio_negociado')

        if vehiculo and precio_negociado:
            # CORRECCIÓN AQUÍ: Envolvemos el 0.70 en Decimal('0.70')
            limite_descuento = vehiculo.precio_lista * Decimal('0.70')

            if precio_negociado < limite_descuento:
                self.add_error(
                    'precio_negociado',
                    f"El precio negociado es demasiado bajo. No puede ser menor a ${limite_descuento:.2f} (Máximo 30% de descuento)."
                )

        return cleaned_data