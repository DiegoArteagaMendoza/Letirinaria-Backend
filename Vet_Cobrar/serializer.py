from rest_framework import serializers
from Vet_Cobrar.models import Vet_Cobrar

class Vet_CobrarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vet_Cobrar
        fields = [
            'id_cobro',
            'fecha',
            'forma_de_pago',
            'cita',
            'tratamiento',
            'total',
            'vet_usuario',
            'rut'
        ]
        # Hacemos que la API no exija estos campos, ya que los asignaremos automáticamente en la vista
        read_only_fields = ['id_cobro', 'vet_usuario', 'fecha'] 

    def validate(self, data):
        """
        Validación a nivel de objeto para asegurar que viene cita o tratamiento.
        """
        cita = data.get('cita')
        tratamiento = data.get('tratamiento')

        if not cita and not tratamiento:
            raise serializers.ValidationError({"error": "Debe indicar una cita o un tratamiento para generar el cobro."})

        if cita and tratamiento:
            raise serializers.ValidationError({"error": "El cobro no puede estar asociado a una cita y a un tratamiento a la vez."})

        return data