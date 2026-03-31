from django.urls import path
from Vet_Mascotas import views

urlpatterns = [
    path('crear/', views.mascotas_create, name='mascotas-create'),
    path('listar/', views.mascotas_list, name='mascotas-list'),
    path('dueno/<str:rut>', views.masctoa_por_rut_dueno, name='mascotas-list-dueno'),
    path('chip/<str:chip>', views.masctoa_por_nro_chip, name='mascotas-list-chip'),
    path('datosdueno/<str:rut>',views.obtener_datos_dueno, name='datos-dueno'),
]