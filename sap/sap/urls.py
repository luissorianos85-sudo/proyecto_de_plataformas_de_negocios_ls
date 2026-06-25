
from django.contrib import admin
from django.urls import path

from webapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.cotizacion_list, name='cotizacion_list'),
    path('nueva/', views.cotizacion_create, name='cotizacion_create'),
    path('editar/<int:pk>/', views.cotizacion_update, name='cotizacion_update'),
    path('eliminar/<int:pk>/', views.cotizacion_delete, name='cotizacion_delete'),
    path('autorizar/<int:pk>/', views.autorizar_venta, name='autorizar_venta'),
    path('rechazar/<int:pk>/', views.rechazar_venta, name='rechazar_venta'),
]
