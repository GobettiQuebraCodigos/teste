from django import forms
from teste.models import Pessoa, Cachorro

class PessoaForm(forms.ModelForm):
    class Meta:
        Model = Pessoa
        fields = ['Nome', 'Idade', 'Peso']
        labels = {'Nome': 'Nome da pessoa', 'Idade': 'Idade da pessoa', 'Peso': 'Peso da pessoa'}

class CachorroForm(forms.ModelForm):
    class Meta:
        Model = Cachorro
        fields = ['Raca', 'Tutor', 'Idade', 'Descricao']
        labels = {'Raca': 'Raça do cachorro', 'Tutor': 'Nome do tutor', 'Idade': 'Idade do cachorro', 'Descricao': 'Descrição do cachorro'}
