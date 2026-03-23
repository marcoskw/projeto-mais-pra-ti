from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from .views import CadastroUsuarioView

app_name = 'usuarios'

urlpatterns = [
    path('cadastro/', CadastroUsuarioView.as_view(), name='cadastro'),
    path('login/', LoginView.as_view(template_name='usuarios/login.html'), name='login'),
    path('sair/', LogoutView.as_view(next_page='usuarios:login'), name='logout'),
]