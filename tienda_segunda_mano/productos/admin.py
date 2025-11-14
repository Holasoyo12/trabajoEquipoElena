from django.contrib import admin
from .models import Producto

class AdministrarProducto(admin.ModelAdmin):
    readonly_fields = ('created', 'updated')
    list_display = ('titulo', 'precio', 'categoria', 'tamaño', 'color', 'ubicacion', 'vendedor')
    search_fields = ('titulo', 'categoria', 'ubicacion', 'vendedor__username')
    date_hierarchy = 'created'
    list_filter = ('categoria', 'tamaño', 'color', 'ubicacion', 'created')

admin.site.register(Producto, AdministrarProducto)
