from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "price", "stock", "created_at")
    list_display_links = ("id", "name")
    search_fields = ("name", "description")
    list_filter = ("created_at",)
    ordering = ("-created_at",)
    readonly_fields = ("created_at",)

    # Ejemplo: permitir borrar sólo a usuarios con perm 'delete_product'
    def has_delete_permission(self, request, obj=None):
        return request.user.has_perm("products.delete_product")
