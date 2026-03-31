from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from Vet_Tratamientos.serializer import Vet_TratamientosSerializer
from Vet_Tratamientos.models import Vet_Tratamientos
from Leterinaria_Funciones.authentication import CustomJWTAuthentication

@api_view(['POST'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def tratamientos_create(request):
    serializer = Vet_TratamientosSerializer(data=request.data)
    
    if serializer.is_valid():
        serializer.save(vet_usuario=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def tratamientos_list_todo(request):
    usuario = request.user.id_usuario
    tratamientos = Vet_Tratamientos.objects.listar_tratamientos_todo(usuario)
    serializer = Vet_TratamientosSerializer(tratamientos, many=True)
    if serializer.is_valid():
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def tratamientos_list_pendiente(request):
    usuario = request.user.id_usuario
    tratamientos = Vet_Tratamientos.objects.listar_tratamientos_pendientes(usuario)
    serializer = Vet_TratamientosSerializer(tratamientos, many=True)
    if serializer.is_valid():
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def tratamientos_list_atendidas(request):
    usuario = request.user.id_usuario
    tratamientos = Vet_Tratamientos.objects.listar_tratamientos_atendidas(usuario)
    serializer = Vet_TratamientosSerializer(tratamientos, many=True)
    if serializer.is_valid():
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['PATCH'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def cambiar_estado_tratamientos(request):
    usuario = request.user.id_usuario
    cita = Vet_Tratamientos.objects.cambiar_estado(usuario, request.id_cita)
    serializer = Vet_TratamientosSerializer(cita)
    if serializer.is_valid():
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)