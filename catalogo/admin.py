from django.contrib import admin
from .models import ProductoServicio, Paquete, Partner, SolicitudCotizacion

@admin.register(ProductoServicio)
class ProductoServicioAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'tipo', 'categoria', 'destacado')
    search_fields = ('nombre', 'descripcion', 'tecnologias')
    list_filter = ('tipo', 'categoria', 'destacado')

@admin.register(Paquete)
class PaqueteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'orden')

@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria')


@admin.register(SolicitudCotizacion)
class SolicitudCotizacionAdmin(admin.ModelAdmin):
    list_display = ('nombre_empresa', 'paquete', 'contacto', 'correo', 'fecha')
    search_fields = ('nombre_empresa', 'contacto', 'correo', 'paquete')
    list_filter = ('paquete', 'fecha')
