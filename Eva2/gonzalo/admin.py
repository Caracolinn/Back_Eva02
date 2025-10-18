from django.contrib import admin
from .models import Producto
class productoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'precio', 'stock')
    
admin.site.register(Producto, productoAdmin)
# Register your models here.
