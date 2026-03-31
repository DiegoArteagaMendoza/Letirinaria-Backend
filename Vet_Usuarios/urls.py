from django.urls import path
from Vet_Usuarios import views

urlpatterns = [
    path('crear/', views.usuarios_create, name='usuarios-create'),
    path('listar/', views.usuarios_list, name='usuarios-list'),
    path('login/', views.login_view, name='login'),
    path('me/', views.usuario_perfil, name='login'),
]