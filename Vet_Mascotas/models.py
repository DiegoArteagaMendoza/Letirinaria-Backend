from django.db import models
from django.conf import settings
from Vet_Mascotas.queryset import Vet_MascotasQuerySet

class Vet_Mascotas(models.Model):
    id_mascota = models.AutoField("Codigo de registro mascota", primary_key=True)
    # Datos mascota
    nombre = models.CharField(max_length=100)
    raza = models.CharField(max_length=100)
    fecha_nacimiento = models.DateField()
    edad = models.IntegerField()
    color = models.CharField(max_length=50)
    peso = models.IntegerField(default=0)
    nro_chip = models.CharField(max_length=50, unique=True) 
    estado = models.BooleanField(default=True) # 1 = activo
    
    # Datos dueno/a
    papa_mama = models.CharField(max_length=150, verbose_name="Dueño/a")
    rut_papa_mama = models.CharField(max_length=12)
    correo_papa_mama = models.EmailField()
    telefono_papa_mama = models.CharField(max_length=9)
    
    # Relacion Veterinario/a (Vet_Usuarios)
    vet_usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL, # Vet_Usuarios.Vet_Usuarios definido en settings
        on_delete=models.CASCADE,
        related_name='mascotas_registradas',
        verbose_name='Registrado por'
    )
    
    objects = Vet_MascotasQuerySet.as_manager()
    
    class Meta:
        db_table = 'VET_Mascotas'
        managed = True
        verbose_name = "Mascota"
        verbose_name_plural = "Mascotas"
        
    def __str__(self):
        return f'Mascota: {self.nombre} - Chip: {self.nro_chip}'