from django.db import models
from django.core.exceptions import ValidationError

class Vet_CobrarQueryset(models.QuerySet):
    
    def crear_cobro(self, vet_usuario, fecha, total, forma_de_pago="Pendiente", cita=None, tratamiento=None):
        if not cita and not tratamiento:
            raise ValidationError("Debe indicar una cita o un tratamiento para generar el cobro.")
            
        if cita and tratamiento:
            raise ValidationError("El cobro no puede estar asociado a una cita y a un tratamiento a la vez.")
            
        return self.create(
            vet_usuario=vet_usuario,
            fecha=fecha,
            total=total,
            forma_de_pago=forma_de_pago,
            cita=cita,
            tratamiento=tratamiento
        )
    
    def listar_cobros_todo(self, usuario_id):
        return self.filter(vet_usuario_id=usuario_id).order_by('-fecha')

    def listar_cobros_pendientes(self, usuario_id):
        return self.filter(vet_usuario_id=usuario_id, forma_de_pago="Pendiente").order_by('-fecha')
    
    def filtrar_cobro_rut_papa_mama(self, usuario_id, rut_papa_mama):
        cobro = self.filter(vet_usuario_id=usuario_id, cita__mascotas__rut_papa_mama=rut_papa_mama)
        if cobro:
            return cobro
        cobro = self.filter(vet_usuario_id=usuario_id, tratamiento__mascotas__rut_papa_mama=rut_papa_mama)