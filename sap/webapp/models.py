from django.db import models

from django.db import models
from django.core.validators import MinValueValidator


class Marca(models.Model):
    nombre = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nombre


class Vehiculo(models.Model):
    ESTADOS_VEHICULO = [
        ('DISPONIBLE', 'Disponible'),
        ('VENDIDO', 'Vendido'),
    ]

    marca = models.ForeignKey(Marca, on_delete=models.PROTECT, related_name='vehiculos')
    modelo = models.CharField(max_length=100)
    caracteristicas = models.TextField()
    precio_lista = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0.01)])
    estado = models.CharField(max_length=20, choices=ESTADOS_VEHICULO, default='DISPONIBLE')

    def __str__(self):
        return f"{self.marca} {self.modelo} (${self.precio_lista})"


class Cotizacion(models.Model):
    ESTADOS_COTIZACION = [
        ('PENDIENTE', 'Pendiente de Aprobación'),
        ('VENTA_CONCRETADA', 'Venta Concretada'),
        ('RECHAZADA', 'Rechazada'),
    ]

    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.CASCADE, related_name='cotizaciones')
    cliente_nombre = models.CharField(max_length=100)
    vendedor_nombre = models.CharField(max_length=100)
    precio_negociado = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0.01)])
    estado = models.CharField(max_length=20, choices=ESTADOS_COTIZACION, default='PENDIENTE')
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cotización #{self.id} - {self.cliente_nombre} ({self.estado})"