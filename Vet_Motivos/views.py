from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from Vet_Motivos.serializer import Vet_MotivosSerializer
from Vet_Motivos.models import Vet_Motivos
from Leterinaria_Funciones.authentication import CustomJWTAuthentication

@api_view(['POST'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def motivos_create(request):
    serializer = Vet_MotivosSerializer(data=request.data)
    
    if serializer.is_valid():
        serializer.save(vet_usuario=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def motivos_list(request):
    usuario = request.user.id_usuario
    motivos = Vet_Motivos.objects.activos(usuario)
    serializer = Vet_MotivosSerializer(motivos, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)