# 🚀 Gerador de Posts e E-mails com Inteligência Artificial

Este é o projeto final do curso, consistindo em uma plataforma web desenvolvida em **Django** que atua como uma ferramenta auxiliar para a criação de conteúdos de marketing. A aplicação integra-se nativamente à **API do Google Gemini** para gerar textos persuasivos, e-mails e imagens baseadas em Inteligência Artificial.

## ✨ Funcionalidades

* **🤖 Geração de Conteúdo Inteligente:** Criação de legendas para redes sociais e textos para e-mail marketing a partir de briefings curtos.
* **🎨 Geração de Imagens:** Criação de imagens exclusivas e sem direitos autorais para acompanhar as postagens usando o modelo multimodal do Google.
* **🎛️ Controle de Criatividade (Temperatura):** Um slider intuitivo que permite ao usuário definir se a resposta da IA deve ser mais técnica e direta (0.0) ou altamente criativa e solta (2.0).
* **📋 Cópia Rápida (Texto ou HTML):** Funcionalidade nativa para copiar o conteúdo em texto puro (para Instagram/WhatsApp) ou em código HTML formatado (para ferramentas de E-mail Marketing).
* **👤 Perfis Personalizados:** Cadastro de usuários com a possibilidade de salvar "Diretrizes de Geração" (tom de voz da marca), que a IA aplica automaticamente em todos os posts.
* **📚 Histórico de Solicitações:** Interface moderna (estilo chat) que salva automaticamente e exibe o histórico de postagens geradas na barra lateral.

## 🛠️ Tecnologias Utilizadas

* **Backend:** Python 3 & Django 6
* **Inteligência Artificial:** `google-genai` (Gemini 2.5 Flash & Gemini 2.5 Flash Image)
* **Banco de Dados:** SQLite (Padrão do Django, pronto para migração para PostgreSQL/MySQL)
* **Frontend:** HTML5, CSS3, Bootstrap 5 e Bootstrap Icons
* **Manipulação de Imagens:** Pillow

---
Criar e ativar o Ambiente Virtual (Virtualenv)
python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt

python manage.py makemigrations
python manage.py migrate

python manage.py createsuperuser

python manage.py runserver

---