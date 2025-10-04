from django.db import models

class Product(models.Model):
    name = models.CharField("Nombre", max_length=150)
    description = models.TextField("Descripción", blank=True)
    price = models.DecimalField("Precio", max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField("Stock", default=0)
    created_at = models.DateTimeField("Fecha de creación", auto_now_add=True)

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        ordering = ["-created_at"]  # más reciente primero

    def __str__(self):
        return f"{self.name} (${self.price})"
