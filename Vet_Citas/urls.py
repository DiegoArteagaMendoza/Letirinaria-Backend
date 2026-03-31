from django.urls import path
from Vet_Citas import views

urlpatterns = [
    path('crear/', views.citas_create, name='citas-create'),
    path('listar/', views.citas_list_pendiente, name='citas-pendientes'),
    path('listar/atendidas/', views.citas_list_atendidas, name='citas-atendidas'),
    path('listar/todas/', views.citas_list_todo, name='citas-todas'),
    path('actualizar/estado/', views.cambiar_estado_cita, name='citas-update-estado'),
]
