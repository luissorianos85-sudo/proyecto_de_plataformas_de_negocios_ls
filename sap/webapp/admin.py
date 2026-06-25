from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Marca, Vehiculo, Cotizacion

# Registra tus modelos aquí para que aparezcan en el panel administrador
admin.site.register(Marca)
admin.site.register(Vehiculo)
admin.site.register(Cotizacion)