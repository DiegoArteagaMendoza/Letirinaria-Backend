from django.db import models
from django.core.exceptions import ValidationError

class Vet_CobrarQueryset(models.QuerySet):
    
    def crear_cobro(self, vet_usuario, fecha, total, forma_de_pago="Pendiente", cita=None, tratamiento=None):
        """
        Crea un cobro validando que pertenezca a una cita o a un tratamiento, pero no a ambos.
        """
        if not cita and not tratamiento:
            raise ValidationError("Debe indicar una cita o un tratamiento para generar el cobro.")
            
        if cita and tratamiento:
            raise ValidationError("El cobro no puede estar asociado a una cita y a un tratamiento a la vez.")
            
        # Si pasa las validaciones, creamos el registro
        return self.create(
            vet_usuario=vet_usuario,
            fecha=fecha,
            total=total,
            forma_de_pago=forma_de_pago,
            cita=cita,
            tratamiento=tratamiento
        )
    
    def listar_cobros_todo(self, usuario_id):
        # Filtra todos los cobros del usuario y los ordena por el más reciente
        return self.filter(vet_usuario_id=usuario_id).order_by('-fecha')

    def listar_cobros_pendientes(self, usuario_id):
        # Filtra solo los cobros que tienen forma de pago "Pendiente"
        return self.filter(vet_usuario_id=usuario_id, forma_de_pago="Pendiente").order_by('-fecha')