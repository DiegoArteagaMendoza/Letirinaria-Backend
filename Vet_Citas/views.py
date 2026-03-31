from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from Vet_Citas.serializer import Vet_CitasSerializer
from Vet_Citas.models import Vet_Citas
from Leterinaria_Funciones.authentication import CustomJWTAuthentication

@api_view(['POST'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def citas_create(request):
    serializer = Vet_CitasSerializer(data=request.data)
    
    if serializer.is_valid():
        serializer.save(vet_usuario=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def citas_list_todo(request):
    usuario = request.user.id_usuario
    citas = Vet_Citas.objects.listar_citas_todo(usuario)
    serializer = Vet_CitasSerializer(citas, many=True)
    if serializer.is_valid():
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def citas_list_pendiente(request):
    usuario = request.user.id_usuario
    citas = Vet_Citas.objects.listar_citas_pendientes(usuario)
    serializer = Vet_CitasSerializer(citas, many=True)
    if serializer.is_valid():
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def citas_list_atendidas(request):
    usuario = request.user.id_usuario
    citas = Vet_Citas.objects.listar_citas_atendidas(usuario)
    serializer = Vet_CitasSerializer(citas, many=True)
    if serializer.is_valid():
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['PATCH'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def cambiar_estado_cita(request):
    usuario = request.user.id_usuario
    cita = Vet_Citas.objects.cambiar_estado(usuario, request.id_cita)
    serializer = Vet_CitasSerializer(cita)
    if serializer.is_valid():
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)