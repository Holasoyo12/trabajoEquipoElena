from django.db import models
from django.contrib.auth.models import User

class Producto(models.Model):
    TAMAÑO_CHOICES = [
        ('XS', 'XS'),
        ('S', 'S'),
        ('M', 'M'),
        ('L', 'L'),
        ('XL', 'XL'),
    ]
    COLOR_CHOICES = [
        ('azul', 'Azul'),
        ('rojo', 'Rojo'),
        ('verde', 'Verde'),
        ('negro', 'Negro'),
        ('blanco', 'Blanco'),
        ('amarillo', 'Amarillo'),
        ('rosa', 'Rosa'),
        ('morado', 'Morado'),
        ('naranja', 'Naranja'),
        ('gris', 'Gris'),
        ('marrón', 'Marrón'),
        ('turquesa', 'Turquesa'),
    ]

    titulo = models.CharField(max_length=200, verbose_name="Título")
    descripcion = models.TextField(verbose_name="Descripción")
    precio = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio")
    categoria = models.CharField(max_length=100, verbose_name="Categoría")
    tamaño = models.CharField(max_length=2, choices=TAMAÑO_CHOICES, blank=True, verbose_name="Tamaño")
    color = models.CharField(max_length=20, choices=COLOR_CHOICES, blank=True, verbose_name="Color")
    ubicacion = models.CharField(max_length=100, verbose_name="Ubicación")
    imagen = models.ImageField(upload_to="productos", null=True, blank=True, verbose_name="Imagen")
    vendedor = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Vendedor")
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        ordering = ["-created"]

    def __str__(self):
        return self.titulo
