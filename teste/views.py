from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from teste.models import Pessoa, Cachorro
from teste.form import PessoaForm, CachorroForm
from django.urls import reverse_lazy


# Create your views here.
class PessoaListView(ListView):
    model = Pessoa
    template_name = 'pessoa_list.html'

class PessoaCreateView(CreateView):
    model = Pessoa
    form_class = PessoaForm
    template_name = 'pessoa_form.html'
    success_url = reverse_lazy

class PessoaUpdateView(UpdateView):
    model = Pessoa
    form_class = PessoaForm
    template_name = 'pessoa_form.html'
    success_url = reverse_lazy

class PessoaDeleteView(DeleteView):
    model = Pessoa
    template_name = 'pessoa_confirm_delete.html'
    success_url = reverse_lazy

##

class CachorroListView(ListView):
    model = Cachorro
    template_name = 'cachorro_list.html'

class CachorroCreateView(CreateView):
    model = Cachorro
    form_class = CachorroForm
    template_name = 'cachorro_form.html'
    success_url = reverse_lazy

class CachorroUpdateView(UpdateView):
    model = Cachorro
    form_class = CachorroForm
    template_name = 'cachorro_form.html'
    success_url = reverse_lazy

class CachoroDeleteView(DeleteView):
    model = Cachorro
    template_name = 'cachorro_confirm_delete.html'
    success_url = reverse_lazy