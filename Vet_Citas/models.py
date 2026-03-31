from django.db import models
from django.db.models.deletion import PROTECT
from django.conf import settings
from Vet_Mascotas.models import Vet_Mascotas
from Vet_Motivos.models import Vet_Motivos
from Vet_Citas.queryset import Vet_CitasQuerySet

class Vet_Citas(models.Model):
    id_cita = models.AutoField("Codigo Cita", primary_key=True)
    motivos = models.ManyToManyField(Vet_Motivos, related_name="Citas_Motivos")
    mascotas = models.ForeignKey(Vet_Mascotas, related_name="Citas_Mascotas", on_delete=PROTECT)
    fecha = models.DateTimeField()
    costo = models.IntegerField(default=0)
    detalle = models.TextField(blank=True,null=True)
    estado = models.CharField(max_length=50, default="Pendiente")
    
    vet_usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL, # Vet_Usuarios.Vet_Usuarios definido en settings
        on_delete=models.CASCADE,
        related_name='citas_registradas',
        verbose_name='Registrado por'
    )
    
    objects = Vet_CitasQuerySet.as_manager()
    
    class Meta:
        db_table = 'VET_Citas'
        managed = True
        
    def __str__(self):
        return f'Mascota: {self.mascotas} - Cita: {self.fecha}'