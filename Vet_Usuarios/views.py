from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from Vet_Usuarios.models import Vet_Usuarios
from Vet_Usuarios.serializer import Vet_UsuariosSerializer
from Leterinaria_Funciones.authentication import CustomJWTAuthentication

@api_view(['POST'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([AllowAny]) # Permite acceso inicial
def usuarios_create(request):
    if request.method == 'POST':
        serializer = Vet_UsuariosSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET'])
@authentication_classes([CustomJWTAuthentication])
def usuarios_list(request):
    if request.method == 'GET':
        if not request.user or not request.user.is_authenticated:
            return Response({'detail': 'No autenticado'}, status=401)
        
        usuarios = Vet_Usuarios.objects.activos()
        serializer = Vet_UsuariosSerializer(usuarios, many=True)
        return Response(serializer.data)

@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    email = request.data.get('correo')
    password = request.data.get('password')
    
    print(email, password)

    if not email or not password:
        return Response({'error': 'Email y password requeridos'}, status=400)

    usuario = Vet_Usuarios.objects.validar_credenciales(email, password)

    if usuario:
        if not usuario.estado:
            return Response({'error': 'Cuenta inactiva'}, status=401)
        
        refresh = RefreshToken.for_user(usuario)
        return Response({
            'refresh': str(refresh),
            'access': str(refresh.access_token),
            'user': {'nombre': usuario.nombre, 'email': usuario.email}
        })
    
    return Response({'error': 'Credenciales inválidas'}, status=401)

@api_view(['GET'])
@authentication_classes([CustomJWTAuthentication])
@permission_classes([IsAuthenticated])
def usuario_perfil(request):
    usuario = request.user
    serializer = Vet_UsuariosSerializer(usuario)
    return Response(serializer.data)