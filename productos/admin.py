from django.contrib import admin

from productos.models import Categoria, Producto

# Register your models here.

#Para que no saparezca igual el grupo de usuarios

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)
    search_fields = ('nombre',)


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'descripcion', 'categoria')
    search_fields = ('codigo', 'nombre')
    list_filter = ('categoria',)