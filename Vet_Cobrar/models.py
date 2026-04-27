from django.db import models
from django.conf import settings
from django.db.models.deletion import PROTECT
from Vet_Citas.models import Vet_Citas
from Vet_Tratamientos.models import Vet_Tratamientos
from Vet_Cobrar.queryset import Vet_CobrarQueryset

class Vet_Cobrar(models.Model):
    id_cobro = models.AutoField("Codigo cobro", primary_key=True)
    fecha = models.DateTimeField()
    forma_de_pago = models.CharField(max_length=50, default="Pendiente")
    cita = models.ForeignKey(Vet_Citas, related_name="Cobro_Cita", blank=True, null=True, on_delete=PROTECT)
    tratamiento = models.ForeignKey(Vet_Tratamientos, related_name="Cobro_Tratamiento", blank=True, null=True, on_delete=PROTECT)
    total = models.IntegerField(default=0)
    rut = models.CharField(max_length=12, unique=True)
    
    vet_usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='cobro_registrado',
        verbose_name='Registrado por'
    )
    
    objects = Vet_CobrarQueryset.as_manager()
    
    class Meta:
        db_table = 'VET_Cobro'
        managed = True
        
    def __str__(self):
        return f'Total: {self.total}'