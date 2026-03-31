from django.db import models

class Vet_MotivosQuerySet(models.QuerySet):
    def crear_motivo(self, **kwargs):
        return self.create(**kwargs)
    
    def por_nombre(self, usuario):
        return self.filter(vet_usuario=usuario)
    
    def activos(self, usuario):
        return self.filter(estado=True).filter(vet_usuario=usuario)
    
    def por_tipo(self, tipo, usuario):
        return self.filter(tipo=tipo).filter(vet_usuario=usuario)
    
    def cambiar_valor(self, nombre, nuevo_valor, usuario):
        motivo = self.filter(nombre=nombre, vet_usuario=usuario)
        if motivo:
            motivo = motivo.update(valor=nuevo_valor)
            return motivo
        return None
    
    def desactivar_motivo(self, nombre, usuario):
        motivo = self.filter(nombre=nombre, vet_usuario=usuario)
        if motivo:
            motivo = motivo.update(estado=False)
            return motivo
        return None