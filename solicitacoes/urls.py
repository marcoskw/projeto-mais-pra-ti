from django.urls import path
from . import views

app_name = 'solicitacoes'

urlpatterns = [
    path('', views.home, name='home'),
    path('post/<int:id>/', views.detalhe_solicitacao, name='detalhe'),
    path('post/<int:id>/gerar-imagem/', views.gerar_imagem, name='gerar_imagem'),
]