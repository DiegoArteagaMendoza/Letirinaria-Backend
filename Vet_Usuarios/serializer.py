from rest_framework import serializers
from Vet_Usuarios.models import Vet_Usuarios

class Vet_UsuariosSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Vet_Usuarios
        fields = ['id_usuario', 'nombre', 'rut', 'email', 'tipo', 'estado', 'is_staff', 'password']
        read_only_fields = ['id_usuario']

    def create(self, validated_data):
        # Llamamos al método personalizado del QuerySet
        return Vet_Usuarios.objects.crear_usuario(**validated_data)