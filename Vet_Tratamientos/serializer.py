from rest_framework import serializers
from Vet_Tratamientos.models import Vet_Tratamientos

class Vet_TratamientosSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vet_Tratamientos
        fields = [
            'id_tratamiento',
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
        return Vet_Tratamientos.objects.crear_cita(**validated_data)