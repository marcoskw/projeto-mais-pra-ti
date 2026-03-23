from django.db import models
from django.contrib.auth.models import User

from core import settings

class Solicitacao(models.Model):
    nome = models.CharField( max_length=200, verbose_name="Nome da Solicitação")
    objetivo = models.CharField(max_length=255, verbose_name="Objetivo")
    resumo_proposta = models.TextField(verbose_name="Resumo da Proposta")
    data_solicitacao = models.DateTimeField(auto_now_add=True, verbose_name="Data da Solicitação")
    texto_gerado = models.TextField(verbose_name="Texto Gerado", blank=True, null=True)
    imagem_gerada = models.ImageField(upload_to='posts_imagens/', blank=True, null=True, verbose_name="Imagem Gerada")
    temperatura = models.FloatField(default=1.0, verbose_name="Nível de Criatividade (Temperatura)")
    usuario = models.ForeignKey(
            settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Usuário Solicitante", related_name="solicitacoes")
    def __str__(self):
        return f"{self.nome} - {self.usuario.username}"
    