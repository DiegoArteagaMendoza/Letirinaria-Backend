from rest_framework import serializers
from Vet_Motivos.models import Vet_Motivos

class Vet_MotivosSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vet_Motivos
        fields = [
            'id_motivo',
            'nombre',
            'descripcion',
            'tipo',
            'valor',
            'vet_usuario'
        ]
        
        read_only_fields = ['id_motivo', 'vet_usuario']
        
    def validar_motivo(self, value):
        if Vet_Motivos.objects.filter(nombre=value).exists():
            raise serializers.ValidationError("Ya existe un motivo registrado con este nombre")
        return value
    
    def create(self, validated_data):
        return Vet_Motivos.objects.crear_motivo(**validated_data)