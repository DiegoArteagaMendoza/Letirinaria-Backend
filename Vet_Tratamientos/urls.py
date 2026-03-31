from django.urls import path
from Vet_Tratamientos import views

urlpatterns = [
    path('crear/', views.tratamientos_create, name='tratamientos-create'),
    path('listar/', views.tratamientos_list_pendiente, name='tratamientos-pendientes'),
    path('listar/atendidas/', views.tratamientos_list_atendidas, name='tratamientos-atendidas'),
    path('listar/todas/', views.tratamientos_list_todo, name='tratamientos-todas'),
    path('actualizar/estado/', views.cambiar_estado_tratamientos, name='tratamientos-update-estado'),
]
