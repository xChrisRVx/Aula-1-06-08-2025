from django.shortcuts import render, redirect
from app.models import *

# Create your views here.

def index(request):
    contatos = Agenda.listar()
    return render(request, 'index.html', {'contatos':contatos})

def novo_contato(request):
    if request.method == "POST":
        nome = request.POST.get('nome')
        telefone = request.POST.get('telefone')
        Agenda.novo(nome, telefone)
        return redirect('index')

    return render(request, 'novo_contato.html')

def deletar(request, id):
    Agenda.deletar(id)
    return redirect('index')