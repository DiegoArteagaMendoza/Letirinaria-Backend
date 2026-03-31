from django.db import models

class Vet_TratramientosQuerySet(models.QuerySet):
    def crear_tratamientos(self, **kwargs):
        return self.create(**kwargs)
    
    def listar_tratamientos_todo(self, usuario):
        return self.filter(vet_usuario=usuario)
    
    def listar_tratamientos_pendientes(self, usuario):
        return self.filter(vet_usuario=usuario).filter(estado="Pendiente")

    def listar_tratamientos_atendidas(self, usuario):
        return self.filter(vet_usuario=usuario).filter(estado="Atendida")
        
    def por_mascota(self, mascota, usuario):
        return self.filter(vet_usuario=usuario).filter(mascotas__nombre__icontains=mascota)
    
    def cambiar_estado(self, usuario, id_cita):
        cita = self.filter(vet_usuario=usuario, id_cita=id_cita)
        if cita:
            cita = cita.update(estado="Atendida")
            return cita
        return None