from django.db import models

class Vet_MascotasQuerySet(models.QuerySet):
    def activos(self, usuario):
        return self.filter(estado=True).filter(vet_usuario=usuario)
    
    def crear_mascota(self, **kwargs):
        return self.create(**kwargs)
    
    def por_vet_usuario(self, vet_id):
        return self.filter(vet_usuario=vet_id)
    
    def por_nro_chip(self, nro_chip):
        return self.filter(nro_chip=nro_chip)
    
    def por_rut_papa_mama(self, rut):
        return self.filter(rut_papa_mama=rut)
    
    def cambiar_estado(self, nro_chip, nuevo_estado):
        mascota = self.filter(nro_chip)
        if mascota:
            mascota = mascota.update(estado=nuevo_estado)
            return mascota
        return None
    
    def buscar_dueno(self, rut):
        mascota = self.filter(rut_papa_mama=rut, estado=True).first()
        if mascota:
            return {
                "nombre": mascota.papa_mama,
                "rut": mascota.rut_papa_mama,
                "correo": mascota.correo_papa_mama,
                "telefono": mascota.telefono_papa_mama
            }
        return None
                