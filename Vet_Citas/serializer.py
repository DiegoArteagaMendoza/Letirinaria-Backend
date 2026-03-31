from rest_framework import serializers
from Vet_Citas.models import Vet_Citas

class Vet_CitasSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vet_Citas
        fields = [
            'id_cita',
            'motivos',
            'mascotas',
            'fecha',
            'costo',
            'detalle',
            'estado',
            'vet_usuario'
        ]
        
        read_only_fields = ['id_cita', 'vet_usuario']
        
    def create(self, validated_data):
        return Vet_Citas.objects.crear_cita(**validated_data)