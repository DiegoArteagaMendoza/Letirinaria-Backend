from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from Vet_Mascotas.serializer import Vet_MascotasSerializer
from Vet_Mascotas.models import Vet_Mascotas
from Leterinaria_Funciones.authentication import CustomJWTAuthentication

@api_view(['POST'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def mascotas_create(request):
    serializer = Vet_MascotasSerializer(data=request.data)
    
    if serializer.is_valid():
        # request.user corresponde al usuario con sesion iniciada
        serializer.save(vet_usuario=request.user)
        
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    print(serializer.errors)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def mascotas_list(request):        
        usuario = request.user.id_usuario
        mascotas = Vet_Mascotas.objects.activos(usuario)
        # print(f"ID USUARIO: {usuario}")
        serializer = Vet_MascotasSerializer(mascotas, many=True)
        return Response(serializer.data)

@api_view(['GET'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def masctoa_por_rut_dueno(request, rut):
    mascotas = Vet_Mascotas.objects.por_rut_papa_mama(rut)
    serializer = Vet_MascotasSerializer(mascotas, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def masctoa_por_nro_chip(request, chip):
    mascotas = Vet_Mascotas.objects.por_nro_chip(chip)
    serializer = Vet_MascotasSerializer(mascotas, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def obtener_datos_dueno(request, rut):
    datos_dueno = Vet_Mascotas.objects.buscar_dueno(rut)
    if datos_dueno:
        return Response(datos_dueno, status=status.HTTP_200_OK)
    return Response(
        {"error": "No se encontró ningún dueño con ese RUT"}, 
        status=status.HTTP_404_NOT_FOUND
    )