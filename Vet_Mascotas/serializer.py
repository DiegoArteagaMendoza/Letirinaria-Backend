from rest_framework import serializers
from Vet_Mascotas.models import Vet_Mascotas

class Vet_MascotasSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vet_Mascotas
        fields = [
            'id_mascota',
            'nombre',
            'raza',
            'fecha_nacimiento',
            'edad',
            'color',
            'peso',
            'nro_chip',
            'estado',
            'papa_mama',
            'rut_papa_mama',
            'correo_papa_mama',
            'telefono_papa_mama',
            'vet_usuario'
        ]
        
        read_only_fields = ['id_mascota', 'vet_usuario']
        
    def validar_nro_chip(self, value):
        if Vet_Mascotas.objects.filter(nro_chip=value).exists():
            raise serializers.ValidationError("Ya existe una mascota registrada con este chip")
        return value
        
    def create(self, validated_data):
        return Vet_Mascotas.objects.crear_mascota(**validated_data)