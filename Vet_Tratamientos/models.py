from django.db import models
from django.db.models.deletion import PROTECT
from django.conf import settings
from Vet_Mascotas.models import Vet_Mascotas
from Vet_Motivos.models import Vet_Motivos
from Vet_Tratamientos.queryset import Vet_TratramientosQuerySet

class Vet_Tratamientos(models.Model):
    id_tratamiento = models.AutoField("Codigo tratamiento", primary_key=True)
    motivos = models.ManyToManyField(Vet_Motivos, related_name="Tratamientos_Motivos")
    mascotas = models.ForeignKey(Vet_Mascotas, related_name="Tratamientos_Mascotas", on_delete=PROTECT)
    fecha = models.DateTimeField()
    costo = models.IntegerField(default=0)
    detalle = models.TextField(blank=True, null=True)
    estado = models.CharField(max_length=50, default="Pendiente")
    
    vet_usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='tratamientos_registradas',
        verbose_name='Registrado por'
    )
    
    objects = Vet_TratramientosQuerySet.as_manager()
    
    class Meta:
        db_table = 'VET_Tratamiento'
        managed = True
        
    def __str__(self):
        return f'Mascota: {self.mascotas} - Tratamiento: {self.motivos}'