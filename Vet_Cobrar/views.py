from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from django.core.exceptions import ValidationError as DjangoValidationError
from Vet_Cobrar.serializer import Vet_CobrarSerializer
from Vet_Cobrar.models import Vet_Cobrar
from Leterinaria_Funciones.authentication import CustomJWTAuthentication

@api_view(['POST'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def cobro_create(request):
    serializer = Vet_CobrarSerializer(data=request.data)
    
    if serializer.is_valid():
        try:
            # Extraemos los datos validados por el serializador
            datos_validados = serializer.validated_data
            
            # Usamos nuestro queryset personalizado para crear el cobro en la BD
            nuevo_cobro = Vet_Cobrar.objects.crear_cobro(
                vet_usuario=request.user,
                fecha=timezone.now(),
                total=datos_validados.get('total', 0),
                forma_de_pago=datos_validados.get('forma_de_pago', 'Pendiente'),
                cita=datos_validados.get('cita'),
                tratamiento=datos_validados.get('tratamiento')
            )
            
            # Devolvemos el objeto creado usando el serializador
            return Response(
                Vet_CobrarSerializer(nuevo_cobro).data, 
                status=status.HTTP_201_CREATED
            )
            
        except DjangoValidationError as e:
            # Capturamos el error si el queryset rechaza la creación
            # e.message extrae el string del error que pusimos en el queryset
            return Response({"error": e.message}, status=status.HTTP_400_BAD_REQUEST)
            
    # Si los datos enviados no son válidos (ej: mandan texto donde va un número)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def cobros_list_todo(request):
    usuario_id = request.user.id_usuario
    cobros = Vet_Cobrar.objects.listar_cobros_todo(usuario_id)
    serializer = Vet_CobrarSerializer(cobros, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['GET'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def cobros_list_pendientes(request):
    usuario_id = request.user.id_usuario
    cobros = Vet_Cobrar.objects.listar_cobros_pendientes(usuario_id)
    serializer = Vet_CobrarSerializer(cobros, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['GET'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def cobros_filtrar_cobro_rut_papa_mama(request, rut_papa_mama):
    usuario_id = request.user.id_usuario
    cobros = Vet_Cobrar.objects.filtrar_cobro_rut_papa_mama(usuario_id, rut_papa_mama)
    serializer = Vet_CobrarSerializer(cobros, many=True)
    if serializer:
        return Response(serializer.data, status=status.HTTP_200_OK)
    else:
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)