import os
from google import genai
from google.genai import types
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Solicitacao
from django.contrib import messages
from django.core.files.base import ContentFile

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

@login_required
def home(request):
    if request.method == 'POST':
        nome_post = request.POST.get('nome')
        objetivo_post = request.POST.get('objetivo')
        resumo_post = request.POST.get('resumo_proposta')
        
        temperatura_post = request.POST.get('temperatura', 1.0)

        if nome_post and objetivo_post and resumo_post:
            try:
                temp_float = float(temperatura_post)
            except ValueError:
                temp_float = 1.0

            parametros_user = request.user.parametros_geracao
            regras_adicionais = f"Siga rigorosamente este estilo/tom de voz: {parametros_user}" if parametros_user else "Use um tom profissional e engajador."

            prompt = f"""
            Você é um especialista em marketing digital. Crie um post para redes sociais com as seguintes informações:
            - Tema/Nome: {nome_post}
            - Objetivo da postagem: {objetivo_post}
            - Resumo da ideia: {resumo_post}
            
            Diretrizes do cliente: {regras_adicionais}
            
            IMPORTANTE: Retorne a resposta APENAS em formato HTML válido (utilize tags como <p>, <strong>, <br> para formatar o texto e deixá-lo visualmente agradável). NÃO coloque a resposta dentro de blocos de código Markdown (como ```html), devolva apenas o HTML puro. Inclua emojis relevantes e hashtags no final.
            """

            try:
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        temperature=temp_float, 
                    )
                )
                texto_ia = response.text
            except Exception as e:
                texto_ia = f"Erro ao gerar conteúdo: {str(e)}"

            nova_solicitacao = Solicitacao.objects.create(
                nome=nome_post,
                objetivo=objetivo_post,
                resumo_proposta=resumo_post,
                texto_gerado=texto_ia,
                temperatura=temp_float,
                usuario=request.user
            )
            
            return redirect('solicitacoes:detalhe', id=nova_solicitacao.id)

    historico = Solicitacao.objects.filter(usuario=request.user).order_by('-data_solicitacao')
    contexto = {'solicitacoes': historico}
    return render(request, 'solicitacoes/home.html', contexto)


@login_required
def detalhe_solicitacao(request, id):
    solicitacao_atual = get_object_or_404(Solicitacao, id=id, usuario=request.user)
    historico = Solicitacao.objects.filter(usuario=request.user).order_by('-data_solicitacao')
    
    contexto = {
        'solicitacoes': historico,
        'solicitacao_atual': solicitacao_atual
    }
    return render(request, 'solicitacoes/home.html', contexto)

@login_required
def gerar_imagem(request, id):
    solicitacao = get_object_or_404(Solicitacao, id=id, usuario=request.user)
    prompt_imagem = f"Fotografia profissional, alta qualidade, sem texto escrito, para publicidade. Tema: {solicitacao.nome}. Ideia: {solicitacao.resumo_proposta}."

    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash-image',
            contents=prompt_imagem,
            config=types.GenerateContentConfig(
                response_modalities=["IMAGE"], 
                image_config=types.ImageConfig(
                    aspect_ratio="1:1"
                )
            )
        )

        image_bytes = response.parts[0].inline_data.data
        nome_ficheiro = f"post_{solicitacao.id}_imagem.jpg"
        
        solicitacao.imagem_gerada.save(nome_ficheiro, ContentFile(image_bytes), save=True)
        
        messages.success(request, "Imagem gerada com sucesso!")
            
    except Exception as e:
        print(f"Erro ao gerar imagem: {e}")
        messages.error(request, f"Erro da IA: {str(e)}") 

    return redirect('solicitacoes:detalhe', id=solicitacao.id)