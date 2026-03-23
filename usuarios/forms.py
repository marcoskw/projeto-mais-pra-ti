from django.contrib.auth.forms import UserCreationForm
from django import forms
from .models import Usuario

class UsuarioCadastroForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Usuario
        fields = ('username', 'email', 'parametros_geracao')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'
            
        self.fields['parametros_geracao'].widget.attrs['rows'] = 3
        self.fields['parametros_geracao'].widget.attrs['placeholder'] = "Ex: 'Estilo criativo e empolgante' ou 'Estilo sério e direto'."
        self.fields['parametros_geracao'].widget.attrs['style'] = "border-left: 1px solid transparent;"