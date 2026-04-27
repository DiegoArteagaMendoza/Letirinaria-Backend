from django.urls import path
from Vet_Cobrar import views

urlpatterns = [
    path('crear/', views.cobro_create, name='cobros-create'),
    path('listar/', views.cobros_list_pendientes, name='cobros-pendientes'),
    path('listar/todas/', views.cobros_list_todo, name='cobros-todas'),
    path('listar/cobros/rut', views.cobros_filtrar_cobro_rut_papa_mama, name='cobros-rut-papa-mama')
]