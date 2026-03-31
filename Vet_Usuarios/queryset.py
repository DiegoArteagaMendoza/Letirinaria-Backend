from django.db import models
from django.contrib.auth.hashers import make_password

class Vet_UsuariosQuerySet(models.QuerySet):
    def activos(self):
        return self.filter(estado=True)

    def independientes(self):
        return self.filter(tipo=True)

    def crear_usuario(self, email, password=None, **extra_fields):
        """
        Crea un usuario encriptando la contraseña manualmente.
        """
        if not email:
            raise ValueError('El email es obligatorio')
        
        email = email.lower() # Normalización básica
        # Encriptamos la contraseña antes de crear el registro
        if password:
            password = make_password(password)
            
        return self.create(email=email, password=password, **extra_fields)

    def validar_credenciales(self, email, password):
        """
        Busca al usuario y verifica su contraseña usando check_password.
        """
        try:
            usuario = self.get(email=email)
            if usuario.check_password(password):
                return usuario
        except models.ObjectDoesNotExist:
            return None
        return None

    def eliminar_logico(self, id_usuario):
        return self.filter(id_usuario=id_usuario).update(estado=False)