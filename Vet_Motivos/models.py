from django.db import models
from Vet_Motivos.queryset import Vet_MotivosQuerySet
from django.conf import settings

class Vet_Motivos(models.Model):
    id_motivo = models.AutoField("Codigo del tipo de cita o tratamiento", primary_key=True)
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    tipo = models.CharField(max_length=50) # Consulta o Tratamiento
    valor = models.PositiveIntegerField(default=0)
    estado = models.BooleanField(default=True) # 1 activo, 0 inactivo
    
    vet_usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL, # Vet_Usuarios.Vet_Usuarios definido en settings
        on_delete=models.CASCADE,
        related_name='motivos_registradas',
        verbose_name='Registrado por'
    )
    
    objects = Vet_MotivosQuerySet.as_manager()
    
    class Meta:
        db_table = 'VET_Motivos'
        managed = True
        unique_together = ('nombre', 'vet_usuario')
        
    def __str__(self):
        return f'{self.nombre} (valor: {self.valor})'