from django.urls import reverse_lazy
from django.views import generic
from .forms import UsuarioCadastroForm

class CadastroUsuarioView(generic.CreateView):
    form_class = UsuarioCadastroForm
    template_name = 'usuarios/cadastro.html'
    success_url = reverse_lazy('usuarios:cadastro')