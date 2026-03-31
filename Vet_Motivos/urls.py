from django.urls import path
from Vet_Motivos import views

urlpatterns = [
    path('crear/', views.motivos_create, name='motivos-create'),
    path('listar/', views.motivos_list, name='motivos-list'),
]
