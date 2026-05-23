from django.contrib import admin
from .models import MensajeContacto, Pedido, PerfilUsuario, Producto


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'precio', 'stock', 'destacado')
    list_filter = ('categoria', 'destacado')
    search_fields = ('nombre', 'descripcion')


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('cliente', 'producto', 'cantidad', 'estado', 'total', 'creado')
    list_filter = ('estado', 'creado')
    search_fields = ('cliente', 'producto__nombre')


@admin.register(MensajeContacto)
class MensajeContactoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'email', 'atendido', 'creado')
    list_filter = ('atendido', 'creado')
    search_fields = ('nombre', 'email', 'mensaje')


admin.site.register(PerfilUsuario)
