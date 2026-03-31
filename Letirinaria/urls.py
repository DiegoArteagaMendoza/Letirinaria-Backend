from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('usuarios/', include('Vet_Usuarios.urls')), 
    path('mascotas/', include('Vet_Mascotas.urls')), 
    path('motivos/', include('Vet_Motivos.urls')),
    path('citas/', include('Vet_Citas.urls')),
    path('tratamientos/', include('Vet_Tratamientos.urls')),
    path('cobros/', include('Vet_Cobrar.urls')),
]