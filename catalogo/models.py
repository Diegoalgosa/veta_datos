from django.db import models

class ProductoServicio(models.Model):
    TIPO_CHOICES = [('Producto', 'Producto'), ('Servicio', 'Servicio')]
    nombre = models.CharField(max_length=140)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    categoria = models.CharField(max_length=90)
    enfoque = models.CharField(max_length=220)
    descripcion = models.TextField()
    valor = models.TextField()
    beneficios = models.TextField(help_text='Separar beneficios con punto y coma')
    tecnologias = models.CharField(max_length=220)
    entregable = models.CharField(max_length=240)
    nivel = models.CharField(max_length=80, default='Profesional')
    destacado = models.BooleanField(default=False)

    def lista_beneficios(self):
        return [b.strip() for b in self.beneficios.split(';') if b.strip()]

    def __str__(self):
        return self.nombre

class Paquete(models.Model):
    nombre = models.CharField(max_length=80)
    alcance = models.TextField()
    soporte = models.TextField()
    orden = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ['orden']

    def __str__(self):
        return self.nombre

class Partner(models.Model):
    nombre = models.CharField(max_length=120)
    categoria = models.CharField(max_length=90)
    descripcion = models.TextField()

    def __str__(self):
        return self.nombre


class SolicitudCotizacion(models.Model):
    paquete = models.CharField(max_length=80)
    nombre_empresa = models.CharField(max_length=140)
    contacto = models.CharField(max_length=120)
    correo = models.EmailField()
    telefono = models.CharField(max_length=40, blank=True)
    necesidad = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre_empresa} - {self.paquete}"
