
from django.shortcuts import render
from .models import Solicitacao


def dashboardAluno(request):     
    return render(request, 'dashboardAluno.html')

def listar_solicitacoes(request):
    solicitacoes = Solicitacao.objects.all()  
    return render(request, 'listar_solicitacoes.html', {'solicitacoes': solicitacoes})

def monitoria(request):     
    return render(request, 'monitoria.html')
